from odoo import models, fields, api
from datetime import date, timedelta

class Property(models.Model):
    _name = "inmobiliaria.property"
    _description = "Propiedad"

    def _default_date_availability(self):
        return date.today() + timedelta(days=90)

    name = fields.Char(string="Nombre", required=True)
    description = fields.Text(string="Descripción")
    postcode = fields.Char(string="Código postal")
    expected_price = fields.Float(string="Precio esperado", required=True)
    best_price = fields.Float(string="Mejor Oferta", compute="_compute_best_price", store=True)
    selling_price = fields.Float(string="Precio de venta", copy=False)
    bedrooms = fields.Integer(string="Habitaciones", default=2)
    living_area = fields.Integer(string="Área habitable")
    facades = fields.Integer(string="Fachadas")
    garage = fields.Boolean(string="Garaje")
    garden = fields.Boolean(string="Jardín")
    garden_area = fields.Integer(string="Área del jardín")
    total_area = fields.Integer(string="Área total", compute="_compute_total_area", store=True)
    garden_orientation = fields.Selection(
        [
            ('north', 'Norte'),
            ('south', 'Sur'),
            ('east', 'Este'),
            ('west', 'Oeste')
        ],
        string="Orientación del jardín"
    )

    date_availability = fields.Date(
        string="Fecha de disponibilidad",
        default=_default_date_availability
    )

    active = fields.Boolean(string="Activo", default=True)
    state = fields.Selection(
        [
            ('new', 'Nuevo'),
            ('offer_received', 'Oferta recibida'),
            ('offer_accepted', 'Oferta aceptada'),
            ('sold', 'Vendido'),
            ('canceled', 'Cancelado')
        ],
        string="Estado",
        required=True,
        default='new',
    )

    property_type_id = fields.Many2one(comodel_name="inmobiliaria.property.type")
    offer_ids = fields.One2many(comodel_name="inmobiliaria.property.offer", inverse_name="property_id", string="Ofertas")
    tag_ids = fields.Many2many(string="Etiquetas", comodel_name="inmobiliaria.property.tag")
    buyer_id = fields.Many2one(comodel_name="res.partner", ondelete="restrict", string="Comprador")
    salesperson_id = fields.Many2one(comodel_name="res.users", ondelete="restrict", string="Vendedor", default = lambda self: self.env.user)

    @api.depends("living_area", "garden_area")
    def _compute_total_area(self):
        for property in self:
            property.total_area = property.living_area + property.garden_area

    @api.depends("offer_ids.price")
    def _compute_best_price(self):
        for property in self:
            property.best_price = max(property.offer_ids.mapped("price"), default = 0)

    @api.onchange("garden")
    def _onchange_garden(self):
        self.garden_area = self.garden and 10
        self.garden_orientation = self.garden and "north"

