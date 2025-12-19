from odoo import fields, models

class SaleSmartphone (models.Model) :
    _name = "sale.smartphone"

    product_id = fields.Char(string="Mã sản phẩm")
    name = fields.Char(string="Tên sản phầm")
    description = fields.Text(string="Mô tả sản phẩm")