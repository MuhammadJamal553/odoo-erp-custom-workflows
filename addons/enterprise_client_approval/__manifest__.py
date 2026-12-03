{
    'name': 'Enterprise Client & Document Approval',
    'version': '17.0.1.0.0',
    'category': 'Operations',
    'summary': 'Manage client onboarding and operational document approvals',
    'author': 'Muhammad Jamal',
    'depends': ['base', 'mail'],
    'data': [
        'security/ir.model.access.csv',
        'views/client_approval_views.xml',
    ],
    'installable': True,
    'application': True,
    'license': 'LGPL-3',
}
