from odoo import fields, models


class ResPartner(models.Model):
    _inherit = 'res.partner'

    seva_booking_count = fields.Integer(
        string='Bookings', compute='_compute_seva_booking_count')
    seva_partner_role = fields.Selection(
        [('customer', 'Customer')], string='System Role',
        compute='_compute_seva_partner_role')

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