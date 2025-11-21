from odoo import models, fields

class Player(models.Model) :
    _name = "player"
    _description = "player name"

    name = fields.Char(string="Tên", require=True)
    image = fields.Binary(string="Ảnh Cầu Thủ",attachment=True)
    country = fields.Char(string="Quốc tịch")
    gender = fields.Selection([ ("male","Nam"),("female", "Nữ") ], string="Giới tính", default="male")
    day_of_birth = fields.Datetime(string="Ngày sinh")
    position = fields.Char(string="Vị trí")
    height = fields.Float(string="Chiều cao")
    weight = fields.Float(string="Cân nặng")


