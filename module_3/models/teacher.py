from odoo import models, fields

class Teacher(models.Model) :
    _name = "teacher"
    _inherits = {"people" : "people_id"}

    people_id = fields.Many2one('people', required=True, ondelete='cascade')

    mgv = fields.Char(string="Mã giáo viên")
    class_name = fields.Char(string="Lớp giảng dạy")




    