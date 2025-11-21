from odoo import http
from odoo.addons.module_controller.controllers.main import QuyetController 

class QuyetController1(QuyetController) :

    @http.route("/quyet")
    def main1_check(self) :
        super(QuyetController1,self).quyet_check()
        # return "inherit"