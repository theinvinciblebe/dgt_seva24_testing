from odoo import _, api, fields, models
from odoo.exceptions import UserError

SEVA_ROLES = [
    ('technician', 'Technician'),
    ('vendor_staff', 'Vendor Admin / Operator'),
    ('operator', 'Operator'),
    ('accountant', 'Accountant'),
    ('admin', 'Admin'),
    ('customer', 'Customer'),
    ('other', 'Other'),
]


class ResUsers(models.Model):
    _inherit = 'res.users'

    seva_role = fields.Selection(
        SEVA_ROLES, string='System Role',
        compute='_compute_seva_role', inverse='_inverse_seva_role', store=True)

    @api.depends('seva_vendor_id', 'seva_staff_vendor_id', 'share', 'group_ids', 'partner_id')
    def _compute_seva_role(self):
        admin = self.env.ref('base.group_system')
        operator = self.env.ref('seva24_booking.group_seva24_operator', raise_if_not_found=False)
        accountant = self.env.ref('account.group_account_user', raise_if_not_found=False)
        booked = self.env['sale.order'].sudo().search([
            ('is_booking', '=', True),
            ('partner_id', 'in', self.mapped('partner_id').ids)]).mapped('partner_id')
        for user in self:
            if user.seva_vendor_id:
                user.seva_role = 'technician'
            elif user.seva_staff_vendor_id:
                user.seva_role = 'vendor_staff'
            elif admin in user.group_ids:
                user.seva_role = 'admin'
            elif operator and operator in user.group_ids:
                user.seva_role = 'operator'
            elif accountant and accountant in user.group_ids:
                user.seva_role = 'accountant'
            elif user.share or user.partner_id in booked:
                user.seva_role = 'customer'
            else:
                user.seva_role = 'other'

    def _inverse_seva_role(self):
        """Save the chosen role as Odoo access groups."""
        role_groups = {
            'operator': self.env.ref('seva24_booking.group_seva24_operator'),
            'accountant': self.env.ref('account.group_account_user'),
            'admin': self.env.ref('base.group_system'),
        }
        internal = self.env.ref('base.group_user')
        for user in self:
            role = user.seva_role
            if role in ('customer', 'other'):
                raise UserError(_(
                    "Choose a role: Technician, Vendor Admin / Operator, "
                    "Operator, Accountant or Admin."))
            if user.id == self.env.uid:
                raise UserError(_("You cannot change your own role."))
            if role == 'technician' and not user.seva_vendor_id:
                raise UserError(_("Choose the vendor this technician works for."))
            if role == 'vendor_staff' and not user.seva_staff_vendor_id:
                raise UserError(_("Choose the vendor this Admin / Operator works for."))
            commands = [(3, group.id) for group in role_groups.values()]
            if role in role_groups:
                commands += [(4, role_groups[role].id), (4, internal.id)]
            user.sudo().write({'group_ids': commands})
