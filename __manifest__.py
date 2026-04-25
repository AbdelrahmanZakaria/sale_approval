{
    'name': 'Sales Order Approval Process',
    'version': '1.0',
    'category': 'Sales',
    'summary': 'Manage sales order approvals for high-value orders',
    'depends': ['sale_management', 'mail'],
    'data': [
        'security/security_groups.xml',
        'security/ir.model.access.csv',
        'views/sale_order_views.xml',
    ],
    'application': True,
    'author': 'Kaizen System Task'
}
