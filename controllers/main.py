from odoo import http, _
from odoo.http import request
from werkzeug.exceptions import NotFound, Forbidden

class DealRoomController(http.Controller):

    @http.route('/deal-room/<model("crm.lead"):lead>', type='http', auth="public", website=True)
    def deal_room_page(self, lead, token=None, **kwargs):
        if not lead.is_room_published:
            raise NotFound()
        
        if not token or token != lead.room_access_token:
            raise Forbidden()

        return request.render('crm_digital_deal_room.deal_room_page', {
            'lead': lead,
            'quotation': lead._get_deal_room_quotation(),
        })
