from odoo import models

class Dog(models.Model) :
    _name = "dog"
    _inherit = "animal.abstract"

    def sound(self) :
        super()._sound()
        return "gâu gâu"
    
    def action_create_dog(self) :
        return {
            "name" : "create dog",
            "res_model" : "transient.model",
            "view_model" : "form",
            "target" : "new",
            "type" : "ir.action.act_window"
        }
