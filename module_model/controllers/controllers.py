# from odoo import http


# class ModuleModel(http.Controller):
#     @http.route('/module_model/module_model', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/module_model/module_model/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('module_model.listing', {
#             'root': '/module_model/module_model',
#             'objects': http.request.env['module_model.module_model'].search([]),
#         })

#     @http.route('/module_model/module_model/objects/<model("module_model.module_model"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('module_model.object', {
#             'object': obj
#         })

