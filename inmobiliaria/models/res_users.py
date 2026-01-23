from odoo import models, fields

class ResUsers(models.Model):
    _inherit = "res.users"

    property_ids = fields.One2many(
        "inmobiliaria.property",
        "salesperson_id",
        string="Propiedades",
        domain=[("state", "in", ["new", "offer_received", "offer_accepted"])],
    )
