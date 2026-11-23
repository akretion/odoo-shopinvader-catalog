# Copyright 2026 Akretion (https://www.akretion.com).
# @author Benoît Guillot <benoit.guillot@akretion.com>
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

from odoo.addons.shopinvader_product.schemas.category import (
    ProductCategory as BaseProductCategory,
)

from .product_filter import ShopinvaderProductFilter


class ProductCategory(BaseProductCategory, extends=True):
    filters: list[ShopinvaderProductFilter] = []

    @classmethod
    def from_product_category(cls, odoo_rec):
        obj = super().from_product_category(odoo_rec)
        obj.filters = [
            ShopinvaderProductFilter.from_attribute(attribute)
            for attribute in odoo_rec._get_shopinvader_filters()
        ]
        return obj
