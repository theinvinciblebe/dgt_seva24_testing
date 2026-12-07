{
    'name': 'Seva24 Accounting',
    'version': '19.0.1.0.0',
    'category': 'Accounting',
    'icon': '/seva24_accounting/static/description/icon.jpg',
    'summary': 'Seva24 accounting menus for journal entries, reports, configuration, and vendor payouts',
    'author': 'Seva24 team',
    'license': 'LGPL-3',
    'depends': ['seva24_booking'],
    'data': [
        'views/journal_entry_views.xml',
        'views/menus.xml',
    ],
    'post_init_hook': 'post_init_hook',
    'installable': True,
    'application': True,
}
