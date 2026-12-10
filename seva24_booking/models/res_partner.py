from odoo import api, fields, models


class ResPartner(models.Model):
    _inherit = 'res.partner'

    is_seva_vendor = fields.Boolean(string='Seva24 Vendor')
    vendor_code = fields.Char(
        string='Vendor Code', size=10,
        help="Short code used in job card numbers, for example GPT in JC/GPT/2026/000029.")
    technician_ids = fields.One2many(
        'res.users', 'seva_vendor_id', string='Technicians')
    staff_ids = fields.One2many(
        'res.users', 'seva_staff_vendor_id', string='Vendor Staff (Admin / Operator)')
    auto_assign_ids = fields.One2many('seva24.auto.assign.vendor', 'vendor_id')

    @api.model
    def _seva_unflag_user_vendors(self):
        """A contact that has a login is a person, not a vendor company."""
        partners = self.sudo().with_context(active_test=False).search([
            ('is_seva_vendor', '=', True), ('user_ids', '!=', False)])
        partners.write({'is_seva_vendor': False})