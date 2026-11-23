# Copyright 2026 Akretion (https://www.akretion.com).
# @author Benoît Guillot <benoit.guillot@akretion.com>
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

{
    "name": "Shopinvader product filter",
    "summary": "Expose filterable attributes on the catalog categories",
    "version": "18.0.1.0.0",
    "development_status": "Alpha",
    "category": "Shopinvader",
    "website": "https://github.com/shopinvader/odoo-shopinvader-catalog",
    "author": "Akretion",
    "license": "AGPL-3",
    "depends": [
        "shopinvader_product",
        "shopinvader_api_settings",
        "shopinvader_sale_channel",
        "sale_channel",
        "attribute_set",
    ],
    "data": [
        "views/product_attribute_views.xml",
        "views/attribute_attribute_views.xml",
        "views/product_category_views.xml",
        "views/sale_channel_views.xml",
    ],
    "installable": True,
}
