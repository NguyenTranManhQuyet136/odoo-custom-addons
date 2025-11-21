# from odoo import http


# class ModuleController(http.Controller):
#     @http.route('/module_controller/module_controller', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/module_controller/module_controller/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('module_controller.listing', {
#             'root': '/module_controller/module_controller',
#             'objects': http.request.env['module_controller.module_controller'].search([]),
#         })

#     @http.route('/module_controller/module_controller/objects/<model("module_controller.module_controller"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('module_controller.object', {
#             'object': obj
#         })

