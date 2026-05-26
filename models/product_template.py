from odoo import models, fields

class ProductTemplate(models.Model):
    _inherit = 'product.template'

    min_delivery_hours = fields.Float(
        string="Minimum Delivery Time (Hours)",
        default=0.0,
        help="Specific minimum time for this product. If 0, it uses the company default."
    )