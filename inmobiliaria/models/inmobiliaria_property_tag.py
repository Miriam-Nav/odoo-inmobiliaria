from odoo import models, fields

class PropertyTag(models.Model):
    _name = "inmobiliaria.property.tag"
    _description = "Etiqueta"

    name = fields.Char(required=True)