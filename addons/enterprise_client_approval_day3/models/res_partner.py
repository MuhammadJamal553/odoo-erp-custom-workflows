from odoo import fields, models, _

class ResPartner(models.Model):
    _inherit = 'res.partner'

    approval_count = fields.Integer(
        string='Approvals',
        compute='_compute_approval_count',
    )

    def _compute_approval_count(self):
        for partner in self:
            partner.approval_count = self.env['enterprise.client.approval'].search_count([
                ('partner_id', '=', partner.id)
            ])

    def action_view_client_approvals(self):
        self.ensure_one()
        return {
            'name': _('Client Approvals'),
            'type': 'ir.actions.act_window',
            'res_model': 'enterprise.client.approval',
            'view_mode': 'tree,form',
            'domain': [('partner_id', '=', self.id)],
            'context': {'default_partner_id': self.id},
        }
