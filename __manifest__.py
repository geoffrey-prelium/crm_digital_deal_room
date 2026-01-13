{
    'name': 'CRM Digital Deal Room',
    'version': '1.0',
    'category': 'Website/Sales',
    'author': 'Geoffrey Lecluse (Prelium)',
    'summary': 'Publish CRM opportunities as personalized web pages',
    'description': """
        This module allows salespersons to publish a CRM opportunity as a private, 
        personalized web page for the client, replacing static PDF quotes.
    """,
    'depends': ['crm', 'website', 'sale_management'],
    'data': [
        'views/crm_lead_views.xml',
        'views/deal_room_templates.xml',
    ],
    'demo': [],
    'installable': True,
    'application': False,
    'license': 'LGPL-3',
}
