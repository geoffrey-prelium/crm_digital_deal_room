import uuid
from werkzeug.urls import url_encode
from odoo import models, fields, api

class CrmLead(models.Model):
    _inherit = 'crm.lead'

    room_access_token = fields.Char('Room Access Token', copy=False, readonly=True)
    room_content = fields.Html('Room Content', sanitize_attributes=False)
    is_room_published = fields.Boolean('Is Room Published', default=False, copy=False)

    def action_publish_room(self):
        for lead in self:
            if not lead.room_access_token:
                lead.room_access_token = str(uuid.uuid4())
            lead.is_room_published = True

    def action_view_room(self):
        self.ensure_one()
        return {
            'type': 'ir.actions.act_url',
            'url': self._compute_room_url(),
            'target': 'new',
        }

    def _compute_room_url(self):
        self.ensure_one()
        if not self.room_access_token:
            return ''
        base_url = self.get_base_url()
        params = {'token': self.room_access_token}
        return f"{base_url}/deal-room/{self.id}?{url_encode(params)}"

    def _get_deal_room_quotation(self):
        self.ensure_one()
        return self.order_ids.filtered(lambda o: o.state in ['draft', 'sent']).sorted('date_order', reverse=True)[:1]
