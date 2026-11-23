# Copyright 2026 Akretion (https://www.akretion.com).
# @author Benoît Guillot <benoit.guillot@akretion.com>
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

from extendable_pydantic import StrictExtendableBaseModel


class ShopinvaderProductFilter(StrictExtendableBaseModel):
    """Filter exposed by the catalog for a product or PIM attribute."""

    name: str
    key: str
    type: str = "string"

    @classmethod
    def from_attribute(cls, odoo_rec):
        return cls.model_construct(
            name=odoo_rec._get_shopinvader_filter_name(),
            key=odoo_rec._get_shopinvader_filter_key(),
            type=odoo_rec._get_shopinvader_filter_type(),
        )
