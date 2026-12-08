from odoo import fields, models


class SevaReminderConfig(models.Model):
    """A reminder program, for example: remind after 180 days (guide p42)."""
    _name = 'seva24.reminder.config'
    _description = 'Seva24 Service Reminder Config'
    _order = 'name'

    name = fields.Char(string='Config Name', required=True)
    description = fields.Text()
    interval_days = fields.Integer(
        string='Re-engagement Interval (Days)', default=180, required=True)
    enabled = fields.Boolean(string='Active', default=True)
    scope = fields.Selection([
        ('global', 'Global (All Booking Categories)'),
        ('category', 'Category-Specific'),
        ('service', 'Service-Specific'),
    ], string='Program Target Scope', default='global', required=True)
    category_ids = fields.Many2many(
        'product.category', 'seva24_reminder_config_category_rel',
        'config_id', 'category_id', string='Categories')
    product_ids = fields.Many2many(
        'product.product', 'seva24_reminder_config_product_rel',
        'config_id', 'product_id', string='Services')
    message_template = fields.Text(
        string='Outreach Message Template',
        help="Use {customer} and {service}. Example: Hi {customer}, it is time to "
             "service your {service} again.")

    _interval_positive = models.Constraint(
        'CHECK(interval_days > 0)', 'The interval must be at least 1 day.')

    def _applies_to(self, order):
        """True if this program fits a service line of the booking."""
        self.ensure_one()
        products = order.order_line.filtered(
            lambda l: not l.display_type and l.product_id).mapped('product_id')
        if not products:
            return False
        if self.scope == 'global':
            return True
        if self.scope == 'service':
            return any(p in self.product_ids for p in products)
        categories = self.env['product.category'].search(
            [('id', 'child_of', self.category_ids.ids)])
        return any(p.categ_id in categories for p in products)