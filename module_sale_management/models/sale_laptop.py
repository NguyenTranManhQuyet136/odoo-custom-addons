from odoo import fields, models, api

class SaleLaptop (models.Model) :
    _name = "sale.laptop"

    product_id = fields.Char(string="Mã sản phẩm")
    name = fields.Char(string="Tên sản phầm")
    description = fields.Text(string="Mô tả sản phẩm")

    def action_print_laptops(self):
        all_laptops = self.search([])
        
        print("\n========== DANH SÁCH LAPTOP ==========")
        for laptop in all_laptops:
            print(f"Mã: {laptop.product_id} | Tên: {laptop.name}")
        print("======================================\n")

    @api.model
    def create(self, vals):
        record = super(SaleLaptop, self).create(vals)
        record.action_print_laptops()
        return record

    def write(self, vals):
        result = super(SaleLaptop, self).write(vals)
        self.action_print_laptops()
        return result




