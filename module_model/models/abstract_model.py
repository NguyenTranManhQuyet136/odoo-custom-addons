from odoo import models,fields


class AnimalAbstract(models.AbstractModel) :
    _name = "animal.abstract"
    _desciption = "Animal Abstract"

    name = fields.Char(string="Tên", required=True)
    gender = fields.Selection([("male", "giống đực"),("female", "giống cái")], string="Giới tính")
    color = fields.Char(string="Màu sắc")
    age = fields.Integer(string="Tuổi")

    def sound(self) :
        pass


