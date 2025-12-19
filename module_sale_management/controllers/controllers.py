# from odoo import http


# class ModuleSaleManagement(http.Controller):
#     @http.route('/module_sale_management/module_sale_management', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/module_sale_management/module_sale_management/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('module_sale_management.listing', {
#             'root': '/module_sale_management/module_sale_management',
#             'objects': http.request.env['module_sale_management.module_sale_management'].search([]),
#         })

#     @http.route('/module_sale_management/module_sale_management/objects/<model("module_sale_management.module_sale_management"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('module_sale_management.object', {
#             'object': obj
#         })

