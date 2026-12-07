from datetime import timedelta
from odoo import api, fields, models, _
from odoo.exceptions import AccessError, ValidationError

class EnterpriseClientApproval(models.Model):
    _name = 'enterprise.client.approval'
    _description = 'Enterprise Client Approval'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'id desc'

    name = fields.Char(
        string='Approval Reference',
        required=True,
        copy=False,
        readonly=True,
        default=lambda self: _('New'),
    )
    partner_id = fields.Many2one(
        'res.partner',
        string='Client',
        required=True,
        tracking=True,
    )
    document_type = fields.Selection(
        [
            ('quotation', 'Sales Quotation'),
            ('contract', 'Service Contract'),
            ('credit_limit', 'Credit Limit Extension'),
        ],
        string='Document Type',
        required=True,
        default='quotation',
        tracking=True,
    )
    submission_date = fields.Date(
        string='Submission Date',
        default=fields.Date.context_today,
        required=True,
    )
    expiry_date = fields.Date(
        string='Valid Until',
        compute='_compute_expiry_date',
        store=True,
        readonly=False,
        tracking=True,
    )
    currency_id = fields.Many2one(
        'res.currency',
        string='Currency',
        default=lambda self: self.env.company.currency_id,
        required=True,
    )
    amount_untaxed = fields.Monetary(
        string='Untaxed Amount',
        currency_field='currency_id',
        required=True,
        tracking=True,
    )
    vat_amount = fields.Monetary(
        string='UAE VAT (5%)',
        currency_field='currency_id',
        compute='_compute_amounts',
        store=True,
    )
    amount_total = fields.Monetary(
        string='Total Amount',
        currency_field='currency_id',
        compute='_compute_amounts',
        store=True,
        tracking=True,
    )
    notes = fields.Text(string='Approval Notes')
    state = fields.Selection(
        [
            ('draft', 'Draft'),
            ('submitted', 'Submitted'),
            ('approved', 'Approved'),
            ('rejected', 'Rejected'),
            ('expired', 'Expired'),
        ],
        string='Status',
        default='draft',
        required=True,
        tracking=True,
    )

    @api.depends('submission_date')
    def _compute_expiry_date(self):
        for record in self:
            if record.submission_date:
                record.expiry_date = record.submission_date + timedelta(days=30)
            else:
                record.expiry_date = False

    @api.depends('amount_untaxed')
    def _compute_amounts(self):
        for record in self:
            record.vat_amount = record.amount_untaxed * 0.05
            record.amount_total = record.amount_untaxed + record.vat_amount

    @api.constrains('amount_untaxed')
    def _check_positive_amount(self):
        for record in self:
            if record.amount_untaxed <= 0:
                raise ValidationError(_('Untaxed Amount must be greater than zero.'))

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get('name', _('New')) == _('New'):
                vals['name'] = (
                    self.env['ir.sequence'].next_by_code('enterprise.client.approval')
                    or _('New')
                )
        return super().create(vals_list)

    def action_submit(self):
        self.write({'state': 'submitted'})

    def action_approve(self):
        if not self.env.user.has_group('enterprise_client_approval.group_approval_manager'):
            raise AccessError(_('Only Approval Managers can approve requests.'))
        self.write({'state': 'approved'})

    def action_reject(self):
        if not self.env.user.has_group('enterprise_client_approval.group_approval_manager'):
            raise AccessError(_('Only Approval Managers can reject requests.'))
        self.write({'state': 'rejected'})

    def action_reset_draft(self):
        self.write({'state': 'draft'})

    @api.model
    def _cron_expire_approvals(self):
        today = fields.Date.context_today(self)
        expired_records = self.search([
            ('state', '=', 'approved'),
            ('expiry_date', '<', today),
        ])
        for record in expired_records:
            record.state = 'expired'
            record.message_post(
                body=_('Authorization automatically marked as Expired (validity ended on %s).', record.expiry_date)
            )
