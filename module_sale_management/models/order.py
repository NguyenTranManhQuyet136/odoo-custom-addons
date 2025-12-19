from odoo import fields, models

class Order (models.Model) :
    _name = "order"

    order_id = fields.Char(string="Mã đơn hàng")
    name = fields.Text(string="Tên khách hàng")
    line_ids = fields.One2many('order.line', 'order_id', string="Chi tiết đơn hàng")

class OrderLine(models.Model):
    _name = 'order.line'

    order_id = fields.Many2one('order', string="Đơn hàng")
    type = fields.Selection([("Laptop","Laptop"),("Smartphone","Điện thoại")],string="Loại sản phẩm",default="Smartphone")

    id_product = fields.Char(string="Mã sản phẩm")
    name = fields.Char(string="Tên sản phẩm")
    laptop_id = fields.Many2one('sale.laptop', string="Laptop")
    smartphone_id = fields.Many2one('sale.smartphone', string="Smartphone")
    quantity = fields.Integer(string="Số lượng", default=1)
    