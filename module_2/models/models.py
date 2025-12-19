from odoo import api, models, fields
from datetime import date

class Player(models.Model) :
    _name = "player"
    _description = "player name"

    name = fields.Char(string="Tên", required=True)
    birthday = fields.Date(string="Ngày sinh")
    student_age = fields.Integer(string="Tuổi", compute='_compute_student_age')
    image = fields.Binary(string="Ảnh Cầu Thủ", attachment=True)
    country = fields.Char(string="Quốc tịch")
    gender = fields.Selection([("male","Nam"),("female", "Nữ")], string="Giới tính", default="male")
    position = fields.Char(string="Vị trí")
    height = fields.Float(string="Chiều cao")
    weight = fields.Float(string="Cân nặng")

    @api.depends('birthday') 
    def _compute_student_age(self):
        current_year = date.today().year
        for record in self:
            if record.birthday:
                record.student_age = current_year - record.birthday.year
            else:
                record.student_age = 0

    @api.onchange('height')
    def _onchange_height(self):
        """
        Demo @api.onchange: 
        - Khi chiều cao thay đổi > 2.0m -> Tự động set vị trí là Thủ môn
        - Hiển thị cảnh báo cho người dùng
        """
        if self.height and self.height > 2.0:
            self.position = 'Thủ môn'
            return {
                'warning': {
                    'title': "Gợi ý",
                    'message': "Chiều cao của cầu thủ > 2.0m, hệ thống đã tự động đặt vị trí là 'Thủ môn'."
                }
            }
            
    @api.model
    def create_test_player(self):
        self.create({
            'name': 'Cầu thủ',
            'birthday': '2000-01-01',
            'gender': 'male',
        })

    
    def create_player(self) :
        self.create({
            "name" : "player",
            "birthday" : "2005-01-01",
            "gender" : "male"
        })
        return {
            "warning": {
                "title": "Thông báo",
                "Message": "Đã tạo thêm player mới"
            }
        }

    def delete_all (self) :
        self.unlink()

    def print_data(self) :
        all_players = self.env["player"].search([])
        tall_player = all_players.filtered(lambda record : record.height > 1.75)

        for player in tall_player :
            print(player.name)


            
    


