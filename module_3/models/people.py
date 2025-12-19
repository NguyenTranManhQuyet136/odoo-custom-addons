from odoo import models, fields

class People(models.Model) :
    _name ="people"
    _description = "people"

    name = fields.Char(string="Tên")
    age = fields.Integer(string="Tuổi")
 
    
    

    

    