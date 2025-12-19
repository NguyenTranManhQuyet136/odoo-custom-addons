from odoo import models, fields

class StudentExtend (models.Model) :
    _inherit = "student"

    gpa = fields.Float(string="Điểm GPA")