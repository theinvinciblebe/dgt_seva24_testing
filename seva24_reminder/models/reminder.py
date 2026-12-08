import logging
from datetime import timedelta

from odoo import api, fields, models

_logger = logging.getLogger(__name__)

REMINDER_STATES = [
    ('pending', 'Pending'),
    ('sent', 'Sent'),
    ('dismissed', 'Dismissed'),
]


class SevaReminder(models.Model):
    """One reminder for one customer, made when a booking is completed."""
    _name = 'seva24.reminder'
    _description = 'Seva24 Service Reminder'
    _order = 'due_date, id'

    order_id = fields.Many2one(
        'sale.order', string='Booking', required=True, ondelete='cascade', index=True)
    booking_ref = fields.Char(related='order_id.booking_ref', string='Booking ID')
    partner_id = fields.Many2one('res.partner', string='Customer', required=True)
    customer_phone = fields.Char(related='partner_id.phone', string='Phone')
    config_id = fields.Many2one(
        'seva24.reminder.config', string='Reminder Program',
        required=True, ondelete='cascade')
    service_name = fields.Char(string='Service Scope')
    due_date = fields.Date(string='Due Date', required=True, index=True)
    state = fields.Selection(
        REMINDER_STATES, string='Outreach Status', default='pending', index=True)
    message = fields.Text(string='Outreach Message')

    _order_config_unique = models.Constraint(
        'UNIQUE(order_id, config_id)', 'This booking already has this reminder.')

    @api.model
    def _create_for_orders(self, orders):
        """Make a reminder for each active program that fits the completed bookings."""
        configs = self.env['seva24.reminder.config'].sudo().search([('enabled', '=', True)])
        today = fields.Date.context_today(self)
        for order in orders.filtered(lambda o: o.is_booking and o.partner_id):
            service = ', '.join(order.order_line.filtered(
                lambda l: not l.display_type and l.product_id).mapped('product_id.display_name'))
            for config in configs:
                if self.search_count([('order_id', '=', order.id),
                                      ('config_id', '=', config.id)]):
                    continue
                if not config._applies_to(order):
                    continue
                message = (config.message_template or '').replace(
                    '{customer}', order.partner_id.name or '').replace('{service}', service)
                try:
                    with self.env.cr.savepoint():
                        self.create({
                            'order_id': order.id,
                            'partner_id': order.partner_id.id,
                            'config_id': config.id,
                            'service_name': service,
                            'due_date': today + timedelta(days=config.interval_days),
                            'message': message,
                        })
                except Exception:
                    # A reminder problem must never stop the job from completing.
                    _logger.exception("Reminder was not created for %s", order.display_name)

    def action_mark_sent(self):
        self.write({'state': 'sent'})

    def action_dismiss(self):
        self.write({'state': 'dismissed'})