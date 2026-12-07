from odoo import fields, models, _
from odoo.exceptions import UserError

class SaleOrder(models.Model):
    _inherit = 'sale.order'

    approval_id = fields.Many2one(
        'enterprise.client.approval',
        string='Client Approval',
        domain="[('partner_id', '=', partner_id), ('state', '=', 'approved')]",
        copy=False,
        tracking=True,
        help='Approved client authorization required for orders above 25,000 AED.',
    )

    def action_confirm(self):
        today = fields.Date.context_today(self)
        for order in self:
            if order.amount_total > 25000.0 and not order.approval_id:
                raise UserError(_(
                    'Sales Orders exceeding 25,000.00 AED require an approved '
                    'Client Approval reference before confirmation.'
                ))
            if order.approval_id:
                if order.approval_id.state != 'approved' or (
                    order.approval_id.expiry_date and order.approval_id.expiry_date < today
                ):
                    raise UserError(_(
                        'Client Approval %(ref)s is expired or no longer active.',
                        ref=order.approval_id.name,
                    ))
                if order.amount_total > order.approval_id.amount_total:
                    raise UserError(_(
                        'Order total (%(order_total).2f AED) exceeds the approved limit '
                        'of %(approval_total).2f AED on %(ref)s.',
                        order_total=order.amount_total,
                        approval_total=order.approval_id.amount_total,
                        ref=order.approval_id.name,
                    ))
        return super().action_confirm()
