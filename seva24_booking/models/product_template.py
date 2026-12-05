from odoo import fields, models


class ProductTemplate(models.Model):
    _inherit = ['product.template', 'mail.thread', 'mail.activity.mixin']

    name = fields.Char(tracking=True)
    type = fields.Selection(tracking=True)
    categ_id = fields.Many2one(tracking=True)
    list_price = fields.Float(tracking=True)
    sequence = fields.Integer(tracking=True)

    # Seva24 "Products & Services" fields (guide p26)
    seva_name_km = fields.Char(string='Name (Khmer)', tracking=True)
    seva_description_km = fields.Text(string='Description (KM)', tracking=True)
    seva_duration_min = fields.Integer(string='Est. Duration (min)', tracking=True)
    seva_technicians_needed = fields.Integer(string='Technicians Needed', default=1, tracking=True)
    seva_visible = fields.Boolean(string='Visible', default=True, tracking=True)
