from odoo import models, fields

class PropertyType(models.Model):
    _name = "inmobiliaria.property.type"
    _description = "Tipo de Propiedad"

    name = fields.Char(required=True)
