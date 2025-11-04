# -*- coding: utf-8 -*-
{
    'name': "erciprojects",

    'summary': "Gestión de usuarios y proyectos",

    'description': """
ErciProjects.
Proyecto realizado por los alumnos de DAM en Ocaña.
El mejor grupo de desarrolladores actualmente.
Si algo fallo no es culpa nuestra.
    """,

    'author': "DAMX",
    'website': "https://www.mahou.com",

    # Categories can be used to filter modules in modules listing
    # Check https://github.com/odoo/odoo/blob/15.0/odoo/addons/base/data/ir_module_category_data.xml
    # for the full list
    'category': 'website',
    'version': '0.1',

    # any module necessary for this one to work correctly
    'depends': ['base'],

    # always loaded
    'data': [
        'security/ir.model.access.csv',
        'reports/departamento_report.xml',
        'views/views.xml',
        'views/templates.xml',  
    ],
    
    'application': True,
    'installable': True,
    'auto_install': False,
    # only loaded in demonstration mode
    'demo': [],
}

