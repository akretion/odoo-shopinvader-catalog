# Copyright 2026 Akretion (https://www.akretion.com).
# @author Benoît Guillot <benoit.guillot@akretion.com>
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

from odoo import fields, models

from odoo.addons.shopinvader_product.models.tools import sanitize_attr_name


class ProductAttribute(models.Model):
    _inherit = "product.attribute"

    is_filterable = fields.Boolean(
        string="Filterable",
        default=False,
        help="If checked, this attribute can be selected as a filter on a "
        "category or as a default filter on a sale channel.",
    )
    filter_key = fields.Char(
        compute="_compute_filter_key",
        help="Technical key used by the frontend to identify the filter: the "
        "name of the field in the product index.",
    )

    def _compute_filter_key(self):
        for attribute in self:
            attribute.filter_key = attribute._get_shopinvader_filter_key()

    def _get_shopinvader_filter_key(self):
        """Name of the field in the product index.

        The variant attributes are exported by ``shopinvader_product`` as a
        ``variant_attributes`` dictionary keyed by the sanitized attribute
        name.
        """
        self.ensure_one()
        return f"variant_attributes.{sanitize_attr_name(self)}"

    def _get_shopinvader_filter_name(self):
        self.ensure_one()
        return self.name or ""

    def _get_shopinvader_filter_type(self):
        """Type of the filter exposed to the frontend.

        Overridden by shopinvader_search_engine_product_filter to expose the
        search engine types.
        """
        self.ensure_one()
        return "string[]" if self.display_type == "multi" else "string"
