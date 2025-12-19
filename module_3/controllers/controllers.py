# from odoo import http


# class Module3(http.Controller):
#     @http.route('/module_3/module_3', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/module_3/module_3/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('module_3.listing', {
#             'root': '/module_3/module_3',
#             'objects': http.request.env['module_3.module_3'].search([]),
#         })

#     @http.route('/module_3/module_3/objects/<model("module_3.module_3"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('module_3.object', {
#             'object': obj
#         })

