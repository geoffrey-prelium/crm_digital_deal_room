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
            'message_sent': kwargs.get('message_sent'),
        })

    @http.route('/deal-room/counter-proposal', type='http', auth="public", methods=['POST'], website=True)
    def deal_room_counter_proposal(self, lead_id, token, message, amount=None, **kwargs):
        lead = request.env['crm.lead'].sudo().browse(int(lead_id))
        if not lead.exists() or not lead.is_room_published or lead.room_access_token != token:
            raise Forbidden()

        msg_body = _("<b>Counter Proposal received from Deal Room</b><br/>")
        if amount:
            msg_body += _("Proposed Amount: %s<br/>") % amount
        msg_body += _("Message: %s") % message

        lead.message_post(body=msg_body, subtype_xmlid="mail.mt_note")

        return request.redirect(f'/deal-room/{lead.id}?token={token}&message_sent=1')
