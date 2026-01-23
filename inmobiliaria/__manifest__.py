# -*- coding: utf-8 -*-
{
    'name': "Inmobiliaria",
    'version': '1.0',
    'depends': ['base'],
    'author': "Miriam Navalon",
    'category': 'Category',
    'description': """
    Description text
    """,
    # data files always loaded at installation
    'data': [
        'security/ir.model.access.csv',
        'views/inmobiliaria_actions.xml',
        'views/inmobiliaria_property_views.xml',
        'views/inmobiliaria_property_type_views.xml',
        'views/inmobiliaria_property_tag_views.xml',
        'views/inmobiliaria_property_offer_views.xml',
        'views/res_users_views.xml',
        'views/inmobiliaria_menus.xml',
        
    ],
    # data files containing optionally loaded demonstration data
    'demo': [
        # 'demo/demo_data.xml',
    ],
    'installable': True,
    'application': True,
    'license': 'LGPL-3',
}