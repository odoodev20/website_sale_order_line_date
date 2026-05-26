import logging
import pytz
from datetime import datetime
from odoo import http
from odoo.http import request

_logger = logging.getLogger(__name__)

class WebsiteSaleLineDate(http.Controller):

    @http.route(['/shop/update_line_dates_batch'], type='json', auth="public", website=True)
    def update_line_dates_batch(self, line_dates, **kw):
        """ Instantly batch-saves all delivery dates when Checkout is clicked """
        order = request.website.sale_get_order()
        
        if not order or not line_dates:
            return {'status': 'error', 'message': 'No data'}
            
        updates = []
        tz_name = request.env.user.tz or request.env.context.get('tz') or 'UTC'
        backend_tz = pytz.timezone(tz_name)
        
        for line_id_str, date_str in line_dates.items():
            if date_str:
                try:
                    line_id = int(line_id_str)
                    
                    clean_date_str = date_str[:16]
                    naive_dt = datetime.strptime(clean_date_str, '%Y-%m-%dT%H:%M')
                    
                    local_dt = backend_tz.localize(naive_dt)
                    utc_dt = local_dt.astimezone(pytz.UTC).replace(tzinfo=None)
                    
                    # Add to batch
                    updates.append((1, line_id, {'commitment_date': utc_dt}))
                except Exception as e:
                    _logger.error(f">>> DATE PARSING ERROR: {e}")
                    
        # Write everything to the database in exactly one transaction
        if updates:
            try:
                order.sudo().write({'order_line': updates})
                _logger.info(f">>> BATCH SAVED DATES BEFORE CHECKOUT: {updates}")
                return {'status': 'success'}
            except Exception as e:
                _logger.error(f">>> BATCH WRITE ERROR: {e}")
                return {'status': 'error'}
                
        return {'status': 'success'}