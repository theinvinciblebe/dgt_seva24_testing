{
    'name': 'Seva24 Accounting',
    'version': '19.0.1.0.0',
    'category': 'Accounting',
    'icon': '/seva24_accounting/static/description/icon.jpg',
    'summary': 'Seva24 accounting menus for journal entries, reports, configuration, and vendor payouts',
    'author': 'Seva24 team',
    'license': 'LGPL-3',
    'depends': ['seva24_dashboard', 'account_reports'],
    'data': [
        'views/journal_entry_views.xml',
        'views/menus.xml',
    ],
    'assets': {
        'web.assets_backend': [
            'seva24_accounting/static/src/payout_list_summary.js',
            'seva24_accounting/static/src/payout_list_summary.xml',
            'seva24_accounting/static/src/payout_list_summary.scss',
        ],
    },
    'post_init_hook': 'post_init_hook',
    'installable': True,
    'application': True,
}
