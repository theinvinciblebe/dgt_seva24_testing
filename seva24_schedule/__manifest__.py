{
    'name': 'Seva24 Work Schedule',

    'summary': 'Technician timeline (Day / Week / Month) built from Seva24 job cards',

    'description': """
Long description of module's purpose
    """,

    'author': 'Seva24 team',
    'website': "https://www.yourcompany.com",

    # Categories can be used to filter modules in modules listing
    # Check https://github.com/odoo/odoo/blob/15.0/odoo/addons/base/data/ir_module_category_data.xml
    # for the full list
    'category': 'Sales',
    'version': '19.0.1.0.0',
    'author': 'Seva24 team',
    'license': 'LGPL-3',

    # any module necessary for this one to work correctly
    'depends': ['seva24_booking', 'web_gantt'],

    # always loaded
    'data': [
        # 'security/ir.model.access.csv',
        'views/views.xml',
        'views/templates.xml',
        'views/work_schedule_views.xml',
    ],
    'installable': True,
    'application': False,
    # only loaded in demonstration mode
    'demo': [
        'demo/demo.xml',
    ],
}

