from odoo import models, fields

class People(models.Model) :
    _name = "people"
    _desciption = "day la con nguoi"

    name = fields.Char(string="Name", size=8, trim=True, translate=True )
    available = fields.Boolean(string="Availabel")
    height = fields.Float(string="Height", digits=(2,2))
    age = fields.Integer(string="Age")