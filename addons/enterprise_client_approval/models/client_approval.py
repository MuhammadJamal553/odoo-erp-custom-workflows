from odoo import models, fields, api

class EnterpriseClientApproval(models.Model):
    _name = 'enterprise.client.approval'
    _description = 'Enterprise Client Approval Request'
    _inherit = ['mail.thread', 'mail.activity.mixin']

    name = fields.Char(string='Reference ID', required=True, copy=False, default='New')
    partner_id = fields.Many2one('res.partner', string='Client / Partner', required=True, tracking=True)
    document_type = fields.Selection([
        ('contract', 'Service Contract'),
        ('compliance', 'Compliance & KYC'),
        ('invoice_approval', 'High-Value Invoice Approval'),
    ], string='Document Type', default='contract', required=True, tracking=True)
    submission_date = fields.Date(string='Submission Date', default=fields.Date.context_today)
    amount = fields.Float(string='Contract / Invoice Value', tracking=True)
    notes = fields.Text(string='Operational Notes')
    state = fields.Selection([
        ('draft', 'Draft'),
        ('submitted', 'Pending Approval'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
    ], string='Status', default='draft', tracking=True)

    def action_submit(self):
        for rec in self:
            rec.state = 'submitted'

    def action_approve(self):
        for rec in self:
            rec.state = 'approved'

    def action_reject(self):
        for rec in self:
            rec.state = 'rejected'

    def action_reset_draft(self):
        for rec in self:
            rec.state = 'draft'
