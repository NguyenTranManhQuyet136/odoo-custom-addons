import werkzeug
from odoo import http
from odoo.http import request
import json

class QuyetController(http.Controller) :

    @http.route(["/quyet","/quyet1","/quyet2"], auth="public", type="http")
    def quyet_check(self) :
        return("quyet check check check check") 

    # def quyet_check(self,id) :
    #     return "quyet check %s" % id  

    # @http.route("/quyet", auth="public")
    # def quyet_check(self) :
    #     return werkzeug.utils.redirect("https://www.youtube.com/")
    
    # @http.route("/quyet", auth="public")
    # def quyet_checl(self) :
    #     return request.render("web.login")

    # @http.route("/quyet", auth="public")
    # def quyet_check(self) :
    #     return json.dumps({
    #         "check" : "check123"
    #     })