from odoo import models, fields, api, _

class PropertyType(models.Model):
    _name = "inmobiliaria.property.type"
    _description = "Tipo de Propiedad"
    _order = "sequence"

    _sql_constraints = [
        ('unique_type_name', 'UNIQUE(name)', 'El nombre del tipo de propiedad debe ser único.'),
    ]

    sequence = fields.Integer(default=1)
    name = fields.Char(required=True)
    property_ids = fields.One2many("inmobiliaria.property", "property_type_id", string="Propiedades")
    offer_ids = fields.One2many("inmobiliaria.property.offer", "property_type_id")
    offer_count = fields.Integer(compute="_compute_offer_count")

    @api.depends("offer_ids")
    def _compute_offer_count(self):
        for offer in self:
            offer.offer_count = len(offer.offer_ids)

    def action_open_offer_ids(self):
        self.ensure_one()
        return {
            "name": _("Ofertas"),
            "type": "ir.actions.act_window",
            "view_mode": "list,form",
            "res_model": "inmobiliaria.property.offer",
            "domain": [["property_type_id", "=", self.id]],
            "context": {"default_property_type_id": self.id},
        }
