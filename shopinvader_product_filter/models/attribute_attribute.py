# Copyright 2026 Akretion (https://www.akretion.com).
# @author Benoît Guillot <benoit.guillot@akretion.com>
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

from odoo import api, fields, models

# Mapping between the PIM attribute types and the search engine field types.
PIM_TO_SE_TYPE = {
    "boolean": "bool",
    "char": "string",
    "text": "string",
    "select": "string",
    "multiselect": "string[]",
    "integer": "int32",
    "float": "float32",
    "date": "string",
    "datetime": "string",
    "binary": "object",
}


class AttributeAttribute(models.Model):
    _inherit = "attribute.attribute"

    is_filterable = fields.Boolean(
        string="Filterable",
        default=False,
        help="If checked, this attribute can be selected as a filter on a "
        "category or as a default filter on a sale channel.",
    )

    @api.depends("field_description", "name")
    def _compute_display_name(self):
        """Show the label of the attribute, not its technical name."""
        for record in self:
            record.display_name = record.field_description or record.name

    def _get_shopinvader_filter_key(self):
        """Name of the field in the product index.

        The PIM attributes are exported by ``shopinvader_product_attribute_set``
        as an ``attributes`` dictionary keyed by ``export_name`` (the technical
        name without the ``x_`` prefix).
        """
        self.ensure_one()
        return f"attributes.{self.export_name}"

    def _get_shopinvader_filter_name(self):
        self.ensure_one()
        return self.field_description or self.name or ""

    def _get_shopinvader_filter_type(self):
        self.ensure_one()
        return PIM_TO_SE_TYPE.get(self.attribute_type, "string")
