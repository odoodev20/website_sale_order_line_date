from odoo import models, fields
from datetime import timedelta
import pytz

class SaleOrderLine(models.Model):
    _inherit = 'sale.order.line'

    website_commitment_date_str = fields.Char(compute='_compute_website_dates')
    website_min_date_str = fields.Char(compute='_compute_website_dates')
    website_today_str = fields.Char(compute='_compute_website_dates')

    def _compute_website_dates(self):
        tz_name = self.env.user.tz or self.env.context.get('tz') or 'UTC'
        backend_tz = pytz.timezone(tz_name)
        now_utc = fields.Datetime.now()
        
        for line in self:
            # 1. Calculate the currently saved date (if any)
            if line.commitment_date:
                utc_dt = pytz.UTC.localize(line.commitment_date)
                local_dt = utc_dt.astimezone(backend_tz)
                line.website_commitment_date_str = local_dt.strftime('%Y-%m-%dT%H:%M')
            else:
                line.website_commitment_date_str = ''

            # 2. Calculate Strict Minimum Time (Preparation Time)
            prod_hours = line.product_id.min_delivery_hours or 0.0
            comp_hours = line.company_id.default_min_delivery_hours or 0.0
            required_hours = max(prod_hours, comp_hours)
            
            min_utc_dt = now_utc + timedelta(hours=required_hours)
            min_local_dt = pytz.UTC.localize(min_utc_dt).astimezone(backend_tz)
            line.website_min_date_str = min_local_dt.strftime('%Y-%m-%dT%H:%M')

            # 3. Calculate Midnight Today (To keep the calendar day clickable in the browser)
            today_local_dt = pytz.UTC.localize(now_utc).astimezone(backend_tz).replace(hour=0, minute=0, second=0)
            line.website_today_str = today_local_dt.strftime('%Y-%m-%dT%H:%M')