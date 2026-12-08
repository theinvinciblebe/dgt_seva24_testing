# from odoo import http


# class Seva24Reminder(http.Controller):
#     @http.route('/seva24_reminder/seva24_reminder', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/seva24_reminder/seva24_reminder/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('seva24_reminder.listing', {
#             'root': '/seva24_reminder/seva24_reminder',
#             'objects': http.request.env['seva24_reminder.seva24_reminder'].search([]),
#         })

#     @http.route('/seva24_reminder/seva24_reminder/objects/<model("seva24_reminder.seva24_reminder"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('seva24_reminder.object', {
#             'object': obj
#         })

