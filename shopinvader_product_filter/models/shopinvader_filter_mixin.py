# Copyright 2026 Akretion (https://www.akretion.com).
# @author Benoît Guillot <benoit.guillot@akretion.com>
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

from odoo import fields, models


class ShopinvaderFilterMixin(models.AbstractModel):
    """Filters selected on a record (category, sale channel, ...).

    Two kinds of attributes can be used as filters: the variant attributes
    (`product.attribute`) and the PIM attributes (`attribute.attribute`).
    They are declared here once, hosts only inherit the mixin.

    The relation tables are not forced: Odoo derives one per concrete model
    from the table names, so that two hosts never share the same relation.
    """

    _name = "shopinvader.filter.mixin"
    _description = "Shopinvader filters"

    filter_attribute_ids = fields.Many2many(
        comodel_name="product.attribute",
        string="Variant attribute filters",
        domain="[('is_filterable', '=', True)]",
    )
    filter_pim_attribute_ids = fields.Many2many(
        comodel_name="attribute.attribute",
        string="PIM attribute filters",
        domain="[('is_filterable', '=', True)]",
    )

    def _get_shopinvader_filters(self):
        """Records selected as filters, whatever their kind."""
        self.ensure_one()
        return list(self.filter_attribute_ids) + list(self.filter_pim_attribute_ids)
