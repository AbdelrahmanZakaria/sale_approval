from odoo import models, fields, _
from odoo.exceptions import UserError


class SaleOrder(models.Model):
    _inherit = 'sale.order'

    requires_management_approval = fields.Boolean(
        string='Requires Management Approval',
        default=False,
        readonly=True,
        tracking=True)

    approved_by_id = fields.Many2one(
        comodel_name='res.users',
        string='Approved By',
        readonly=True,
        tracking=True)


    def action_confirm(self):
        for order in self:
            if order.amount_total > 5000 and not order.approved_by_id:
                self.ensure_one()
                self.write({'requires_management_approval': True})
                self.env.cr.commit()
                raise UserError(_(
                    'This order exceeds $5,000 and requires management approval.'))

                return {'next': {
                    'type': 'ir.actions.act_window',
                    'res_model': 'sale.order',
                    'res_id': order.id,
                    'view_mode': 'form',
                    'target': 'current',},}
        return super(SaleOrder, self).action_confirm()


    def action_approve_order(self):
        for order in self:
            order.approved_by_id = self.env.user.id
            self.write({'requires_management_approval': False})

            order.message_post(
                body=f"Order approved by {self.env.user.name}",
                message_type = 'notification'
            )
        return self.action_confirm()
