from odoo import api, fields, models
from odoo.exceptions import AccessError


class ResPartner(models.Model):
    _inherit = 'res.partner'

    seva24_currency_id = fields.Many2one(
        'res.currency', compute='_compute_seva24_payouts', string='Payout Currency',
        groups='account.group_account_user')
    seva24_payout_eligible = fields.Monetary(
        compute='_compute_seva24_payouts', currency_field='seva24_currency_id',
        string='Eligible to pay', groups='account.group_account_user')
    seva24_payout_pending = fields.Monetary(
        compute='_compute_seva24_payouts', currency_field='seva24_currency_id',
        string='Pending customer payment', groups='account.group_account_user')
    seva24_payout_total = fields.Monetary(
        compute='_compute_seva24_payouts', currency_field='seva24_currency_id',
        string='Total payable', groups='account.group_account_user')
    seva24_payout_earned = fields.Monetary(
        compute='_compute_seva24_payouts', currency_field='seva24_currency_id',
        string='Earned in period', groups='account.group_account_user')
    seva24_payout_paid = fields.Monetary(
        compute='_compute_seva24_payouts', currency_field='seva24_currency_id',
        string='Paid out in period', groups='account.group_account_user')

    @api.model
    def get_seva24_payout_summary(self):
        if not self.env.user.has_group('account.group_account_user'):
            raise AccessError('You are not allowed to view Seva24 vendor payouts.')
        vendors = self.search([('is_seva_vendor', '=', True), ('user_ids', '=', False)])
        values = vendors.read([
            'seva24_currency_id', 'seva24_payout_eligible', 'seva24_payout_pending',
            'seva24_payout_total', 'seva24_payout_paid',
        ])
        currency = self.env.company.currency_id
        return {
            'eligible': sum(row['seva24_payout_eligible'] for row in values),
            'pending': sum(row['seva24_payout_pending'] for row in values),
            'total': sum(row['seva24_payout_total'] for row in values),
            'paid': sum(row['seva24_payout_paid'] for row in values),
            'currency_symbol': currency.symbol,
            'currency_position': currency.position,
        }

    @api.depends_context('uid', 'company', 'allowed_company_ids')
    def _compute_seva24_payouts(self):
        vendors = self.filtered('is_seva_vendor')
        for partner in self - vendors:
            partner.update({
                'seva24_currency_id': self.env.company.currency_id.id,
                'seva24_payout_eligible': 0,
                'seva24_payout_pending': 0,
                'seva24_payout_total': 0,
                'seva24_payout_earned': 0,
                'seva24_payout_paid': 0,
            })
        if not vendors:
            return

        today = fields.Date.context_today(self)
        period_start = today.replace(day=1)
        orders = self.env['sale.order'].search([
            ('is_booking', '=', True), ('vendor_id', 'in', vendors.ids),
            ('booking_state', 'in', ('completed', 'paid')),
        ])
        totals = {vendor.id: {'total': 0.0, 'eligible': 0.0, 'earned': 0.0}
                  for vendor in vendors}
        for order in orders:
            amount = order.vendor_amount
            values = totals[order.vendor_id.id]
            values['total'] += amount
            if order.scheduled_datetime and period_start <= order.scheduled_datetime.date() <= today:
                values['earned'] += amount
            invoices = order.invoice_ids.filtered(
                lambda move: move.state == 'posted' and move.move_type == 'out_invoice')
            invoice_total = sum(invoices.mapped('amount_total'))
            if invoice_total:
                collected = sum(
                    max(0.0, invoice.amount_total - invoice.amount_residual)
                    for invoice in invoices)
                values['eligible'] += amount * min(1.0, collected / invoice_total)

        payments = self.env['account.payment'].search([
            ('partner_id', 'in', vendors.ids), ('partner_type', '=', 'supplier'),
            ('payment_type', '=', 'outbound'), ('state', 'in', ('in_process', 'paid')),
            ('date', '>=', period_start), ('date', '<=', today),
        ])
        paid = {vendor.id: 0.0 for vendor in vendors}
        for payment in payments:
            paid[payment.partner_id.id] += payment.amount

        for vendor in vendors:
            currency = vendor.company_id.currency_id or self.env.company.currency_id
            total = currency.round(totals[vendor.id]['total'])
            eligible = currency.round(totals[vendor.id]['eligible'])
            vendor.update({
                'seva24_currency_id': currency.id,
                'seva24_payout_eligible': eligible,
                'seva24_payout_pending': currency.round(max(total - eligible, 0.0)),
                'seva24_payout_total': total,
                'seva24_payout_earned': currency.round(totals[vendor.id]['earned']),
                'seva24_payout_paid': currency.round(paid[vendor.id]),
            })

    def action_seva24_payout_statement(self):
        self.ensure_one()
        return {
            'type': 'ir.actions.act_window', 'name': '%s — Statement' % self.name,
            'res_model': 'sale.order', 'view_mode': 'list,form',
            'domain': [
                ('is_booking', '=', True), ('vendor_id', '=', self.id),
                ('booking_state', 'in', ('completed', 'paid')),
            ],
        }

    def action_seva24_payout_pay(self):
        self.ensure_one()
        return {
            'type': 'ir.actions.act_window', 'name': 'Pay %s' % self.name,
            'res_model': 'account.payment', 'view_mode': 'form', 'target': 'current',
            'context': {
                'default_partner_id': self.id,
                'default_partner_type': 'supplier',
                'default_payment_type': 'outbound',
                'default_amount': self.seva24_payout_eligible,
            },
        }
