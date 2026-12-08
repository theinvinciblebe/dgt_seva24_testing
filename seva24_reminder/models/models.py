# from odoo import models, fields, api


# class seva24_reminder(models.Model):
#     _name = 'seva24_reminder.seva24_reminder'
#     _description = 'seva24_reminder.seva24_reminder'

#     name = fields.Char()
#     value = fields.Integer()
#     value2 = fields.Float(compute="_value_pc", store=True)
#     description = fields.Text()
#
#     @api.depends('value')
#     def _value_pc(self):
#         for record in self:
#             record.value2 = float(record.value) / 100

