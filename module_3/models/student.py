from odoo import models, fields

class Student(models.Model) :
    _name = "student"
    _inherit = "people"

    msv = fields.Char(string= "Mã sinh viên")
    class_name = fields.Char(string= "Mã lớp")
    status = fields.Selection([("active","đang học"),("inactive", "nghỉ học")])
    