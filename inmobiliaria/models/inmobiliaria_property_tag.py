from odoo import models, fields

class PropertyTag(models.Model):
    _name = "inmobiliaria.property.tag"
    _description = "Etiqueta"
    _order = "name"

    _sql_constraints = [
        ('unique_tag_name', 'UNIQUE(name)', 'El nombre de la etiqueta debe ser único.'),
    ]

    name = fields.Char(required=True)
    color = fields.Integer()