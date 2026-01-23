from datetime import timedelta
from odoo import models, fields, api, _
from odoo.exceptions import UserError

class PropertyOffer(models.Model):
    _name = "inmobiliaria.property.offer"
    _description = "Oferta"
    _order = "price desc"
    
    _sql_constraints = [
        ('check_offer_price', 'CHECK(price > 0)', 'El precio de la oferta debe ser positivo.'),
    ]


    price = fields.Float(string="Precio")
    status = fields.Selection(
        [('accepted', 'Aceptado'), 
         ('refused', 'Rechazado')],
        string= "Status", copy=False
    )
    partner_id = fields.Many2one("res.partner",string="Comprador", required=True)
    property_id = fields.Many2one("inmobiliaria.property", required=True)
    property_type_id = fields.Many2one(related="property_id.property_type_id", store=True)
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

    def action_accept_offer(self): 
        for offer in self: 
            if offer.property_id.state == "sold": 
                raise UserError("No puedes aceptar una oferta para una propiedad ya vendida") 
            
            # Rechazar otras ofertas 
            other_offers = offer.property_id.offer_ids - offer 
            other_offers.write({"status": "refused"}) 
            
            # Aceptar esta 
            offer.status = "accepted" 

            # Actualizar propiedad 
            offer.property_id.write({ 
                "state": "offer_accepted", 
                "selling_price": offer.price, 
                "buyer_id": offer.partner_id.id, 
            }) 
        return True 
    
    def action_refuse_offer(self): 
        for offer in self: 
            offer.status = "refused" 
        return True
    
    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            property_id = vals.get("property_id")
            price = vals.get("price", 0)

            if property_id:
                prop = self.env["inmobiliaria.property"].browse(property_id)

                # No permitir ofertas con precio inferior al máximo existente
                max_price = max(prop.offer_ids.mapped("price"), default=0)
                if price < max_price:
                    raise UserError(_("La oferta debe ser mayor o igual que las existentes."))

                # Cambio de estado si no había ofertas previas
                if not prop.offer_ids:
                    prop.state = "offer_received"

        return super().create(vals_list)


