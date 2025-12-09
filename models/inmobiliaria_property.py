from odoo import models, fields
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
    selling_price = fields.Float(string="Precio de venta", copy=False)
    bedrooms = fields.Integer(string="Habitaciones", default=2)
    living_area = fields.Integer(string="Área habitable")
    facades = fields.Integer(string="Fachadas")
    garage = fields.Boolean(string="Garaje")
    garden = fields.Boolean(string="Jardín")
    garden_area = fields.Integer(string="Área del jardín")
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
