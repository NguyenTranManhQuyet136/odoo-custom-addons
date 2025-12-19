from odoo import models,fields

class VipStudent(models.Model) :
    _name= "vip_student"
    _inherit = "student"


    hocbong = fields.Selection([("Xuất sắc","Xuất sắc"),("Giỏi","Giỏi"),("Khá","Khá")])
    



     