from datetime import timedelta
from odoo import models, fields, api

class PropertyOffer(models.Model):
    _name = "inmobiliaria.property.offer"
    _description = "Oferta"

    price = fields.Float(string="Precio")
    status = fields.Selection(
        [('accepted', 'Aceptado'), 
         ('refused', 'Rechazado')],
        string= "Status", copy=False
    )
    partner_id = fields.Many2one("res.partner",string="Comprador", required=True)
    property_id = fields.Many2one("inmobiliaria.property", required=True)
    validity = fields.Integer(string="Validez (días)",  default=7)
    date_deadline = fields.Date(string="Fecha límite", compute="_compute_date_deadline", inverse="_inverse_date_deadline", store=True)

    @api.depends("create_date", "validity")
    def _compute_date_deadline(self):
        for offer in self:
            offer.date_deadline = fields.Date.add(offer.create_date or fields.Date.today(), days=offer.validity)

    def _inverse_date_deadline(self):
        for offer in self:
            create_date = fields.Date.to_date(offer.create_date)
            offer.validity = (offer.date_deadline - create_date).days
