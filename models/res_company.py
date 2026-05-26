from odoo import models, fields

class ResCompany(models.Model):
    _inherit = 'res.company'

    default_min_delivery_hours = fields.Float(
        string="Default Min Delivery Time (Hours)",
        default=1.5,
        help="Global minimum time required for delivery (e.g., 1.5 for 1 hour 30 mins)."
    )