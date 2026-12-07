from odoo import api, fields, models


SEVA24_ENTRY_TYPES = [
    ('payment', 'Payment'),
    ('loyalty_earn', 'Loyalty Earn'),
    ('completion', 'Completion'),
    ('loyalty_redeem', 'Loyalty Redeem'),
    ('payout', 'Payout'),
    ('cash_sweep', 'Cash Sweep'),
    ('refund_in', 'Refund In'),
    ('refund_out', 'Refund Out'),
    ('manual', 'Manual'),
]


class AccountMove(models.Model):
    _inherit = 'account.move'

    seva24_booking_id = fields.Many2one(
        'sale.order', string='Seva24 Booking', compute='_compute_seva24_booking',
        store=True, help='Booking linked to this accounting entry.')
    seva24_entry_type = fields.Selection(
        SEVA24_ENTRY_TYPES, string='Type', default='manual', copy=False,
        tracking=True, index=True)
    seva24_related = fields.Boolean(
        string='Seva24 Entry', default=False, copy=False, tracking=True,
        help='Include this accounting move in the Seva24 Journal Entries list.')
    seva24_reference = fields.Char(
        string='Reference', compute='_compute_seva24_booking', store=True)
    seva24_description = fields.Char(
        string='Description', compute='_compute_seva24_booking', store=True)
    @api.model_create_multi
    def create(self, vals_list):
        moves = super().create(vals_list)
        for move, vals in zip(moves, vals_list):
            entry_type = vals.get('seva24_entry_type') or move._seva24_guess_entry_type()
            updates = {}
            if 'seva24_entry_type' not in vals:
                updates['seva24_entry_type'] = entry_type
            if entry_type != 'manual' or move.seva24_booking_id:
                updates['seva24_related'] = True
            if updates:
                move.write(updates)
        return moves

    def write(self, vals):
        if vals.get('seva24_entry_type') and vals['seva24_entry_type'] != 'manual':
            vals = dict(vals, seva24_related=True)
        return super().write(vals)

    def _seva24_guess_entry_type(self):
        self.ensure_one()
        booking = self.invoice_line_ids.sale_line_ids.order_id.filtered('is_booking')
        payment = self.origin_payment_id
        if payment and payment.partner_type == 'supplier' and payment.payment_type == 'outbound' \
                and payment.partner_id.is_seva_vendor:
            return 'payout'
        if payment and payment.reconciled_invoice_ids.invoice_line_ids.sale_line_ids.order_id.filtered('is_booking'):
            return 'payment'
        if booking and self.move_type == 'out_refund':
            return 'refund_out'
        if booking and self.move_type == 'in_refund':
            return 'refund_in'
        if booking:
            return 'completion'
        return 'manual'

    @api.depends(
        'invoice_line_ids.sale_line_ids.order_id',
        'invoice_line_ids.sale_line_ids.order_id.is_booking',
        'invoice_line_ids.sale_line_ids.order_id.booking_ref',
        'invoice_line_ids.sale_line_ids.order_id.booking_state',
        'invoice_line_ids.sale_line_ids.order_id.name',
        'invoice_origin', 'name',
    )
    def _compute_seva24_booking(self):
        for move in self:
            booking = move.invoice_line_ids.sale_line_ids.order_id.filtered('is_booking')[:1]
            move.seva24_booking_id = booking
            move.seva24_reference = (booking.booking_ref if booking else move.name) or ''
            if booking:
                move.seva24_description = 'Service completion - %s' % (
                    booking.booking_ref or booking.name)
            else:
                move.seva24_description = move.invoice_origin or move.name or ''
