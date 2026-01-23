from odoo import models, Command

class Property(models.Model):
    _inherit = "inmobiliaria.property"

    def action_sold_property(self):
        
        for property in self:
            self.env["account.move"].create({
            "partner_id": property.buyer_id.id,
            "move_type": "out_invoice",
            "invoice_line_ids": [
                Command.create({
                    "name": "Comisión inmobiliaria 6%",
                    "quantity": 1,
                    "price_unit": property.selling_price * 0.06,
                }),
                Command.create({
                    "name": "Gastos administrativos",
                    "quantity": 1,
                    "price_unit": 100.00,
                }),
            ],
        })

        return super().action_sold_property()
