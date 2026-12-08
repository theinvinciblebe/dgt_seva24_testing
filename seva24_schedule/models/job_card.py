from datetime import timedelta

from odoo import api, fields, models


class SevaJobCard(models.Model):
    _inherit = 'seva24.job.card'

    duration_hours = fields.Float(
        string='Duration (hours)', default=2.0,
        help="How long the job takes. The timeline uses it to draw the block.")
    scheduled_end = fields.Datetime(
        string='Scheduled End', compute='_compute_scheduled_end', store=True)
    customer_name = fields.Char(related='partner_id.name', string='Customer Name')
    vendor_name = fields.Char(related='vendor_id.name', string='Vendor Name')

    start_text = fields.Char(string='Start', compute='_compute_time_text')
    stop_text = fields.Char(string='Stop', compute='_compute_time_text')


    @api.depends_context('tz')
    @api.depends('scheduled_datetime', 'scheduled_end')
    def _compute_time_text(self):
        """Start and stop as text, in the user's time zone."""
        fmt = '%d/%m/%Y %H:%M'
        for card in self:
            start = card.scheduled_datetime
            stop = card.scheduled_end
            card.start_text = fields.Datetime.context_timestamp(card, start).strftime(fmt) if start else ''
            card.stop_text = fields.Datetime.context_timestamp(card, stop).strftime(fmt) if stop else ''

    @api.depends('scheduled_datetime', 'duration_hours')
    def _compute_scheduled_end(self):
        for card in self:
            if card.scheduled_datetime:
                hours = card.duration_hours or 1.0
                card.scheduled_end = card.scheduled_datetime + timedelta(hours=hours)
            else:
                card.scheduled_end = False

    @api.depends_context('seva_schedule')
    @api.depends('name', 'partner_id.name', 'service_name')
    def _compute_display_name(self):
        """On the Work Schedule screen the block shows 'Customer - Service'."""
        if not self.env.context.get('seva_schedule'):
            return super()._compute_display_name()
        for card in self:
            label = ' - '.join(filter(None, [card.partner_id.name, card.service_name]))
            card.display_name = label or card.name