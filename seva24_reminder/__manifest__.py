{
    'name': 'Seva24 Service Reminders',
    'version': '19.0.1.0.0',
    'category': 'Sales',
    'summary': 'Remind customers to book a service again after N days',
    'author': 'Seva24 team',
    'license': 'LGPL-3',
    'depends': ['seva24_booking'],
    'data': [
        'security/ir.model.access.csv',
        'views/reminder_views.xml',
    ],
    'installable': True,
    'application': False,
}