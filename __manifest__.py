{
    'name': 'San Sale Customization',
    'version': '1.0',
    'author': 'Skape Technologies Pvt. Ltd.',
    'category': 'Sales',
    'summary': 'Custom enhancements for Sale Orders',
    'depends': [
        'sale',
        'sale_management'
    ],
    'data': [
       
        'views/custom_external_layout.xml',
        'report/ir_action_report_templates.xml',
        'report/report.xml',
    ],
    'installable': True,
    'application': False,
}
