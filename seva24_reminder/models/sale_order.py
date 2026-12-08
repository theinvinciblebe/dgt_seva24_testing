from odoo import models


class SaleOrder(models.Model):
    _inherit = 'sale.order'

    def _booking_move(self, allowed_from, new_state):
        res = super()._booking_move(allowed_from, new_state)
        if new_state == 'completed':
            self.env['seva24.reminder'].sudo()._create_for_orders(self.sudo())
        return res