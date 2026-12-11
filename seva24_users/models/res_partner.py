from odoo import fields, models


class ResPartner(models.Model):
    _inherit = 'res.partner'

    seva_booking_count = fields.Integer(
        string='Bookings', compute='_compute_seva_booking_count')
    seva_partner_role = fields.Selection(
        [('customer', 'Customer')], string='System Role',
        compute='_compute_seva_partner_role')
    seva24_system_roles = fields.Char(
        string='System Roles', compute='_compute_seva24_system_roles')

    def _compute_seva24_system_roles(self):
        role_labels = dict(self.env['res.users']._fields['seva_role'].selection)
        for partner in self:
            partner.seva24_system_roles = ', '.join(
                role_labels.get(role, role)
                for role in dict.fromkeys(partner.user_ids.mapped('seva_role'))
                if role and role != 'other'
            ) or ('Customer' if partner.seva_booking_count else '')

    def _compute_seva_booking_count(self):
        data = self.env['sale.order']._read_group(
            [('is_booking', '=', True), ('partner_id', 'in', self.ids)],
            ['partner_id'], ['__count'])
        counts = {partner.id: count for partner, count in data}
        for partner in self:
            partner.seva_booking_count = counts.get(partner.id, 0)

    def _compute_seva_partner_role(self):
        for partner in self:
            partner.seva_partner_role = 'customer'
