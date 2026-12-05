{
    'name': 'Enterprise Client & Document Approval',
    'version': '17.0.1.4.0',
    'category': 'Operations',
    'summary': 'Manage client onboarding and operational document approvals',
    'author': 'Muhammad Jamal',
    'depends': ['base', 'mail', 'sale_management'],
    'data': [
        'security/security.xml',
        'security/ir.model.access.csv',
        'data/ir_sequence_data.xml',
        'views/client_approval_views.xml',
        'views/sale_order_views.xml',
        'report/client_approval_report.xml',
    ],
    'installable': True,
    'application': True,
    'license': 'LGPL-3',
}
