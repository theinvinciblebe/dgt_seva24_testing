# from odoo import http


# class Seva24Schedule(http.Controller):
#     @http.route('/seva24_schedule/seva24_schedule', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/seva24_schedule/seva24_schedule/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('seva24_schedule.listing', {
#             'root': '/seva24_schedule/seva24_schedule',
#             'objects': http.request.env['seva24_schedule.seva24_schedule'].search([]),
#         })

#     @http.route('/seva24_schedule/seva24_schedule/objects/<model("seva24_schedule.seva24_schedule"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('seva24_schedule.object', {
#             'object': obj
#         })

