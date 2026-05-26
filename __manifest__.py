{
    'name': 'Website Sale Order Line Date Bridge',
    'version': '18.0.1.0.0',
    'summary': 'Allows customers to select delivery dates per item in the cart.',
    'category': 'Website/Website',
    'license': 'AGPL-3',
    'depends': ['website_sale', 'sale_order_line_date'],
    'data': [
        'views/res_company_views.xml',
        'views/product_template_views.xml',
        'views/website_sale_templates.xml',
    ],
    'installable': True,
    'application': False,
}