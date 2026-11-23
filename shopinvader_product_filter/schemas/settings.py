# Copyright 2026 Akretion (https://www.akretion.com).
# @author Benoît Guillot <benoit.guillot@akretion.com>
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

from odoo.addons.shopinvader_api_settings.schemas.settings import (
    Settings as BaseSettings,
)

from .product_filter import ShopinvaderProductFilter


class Settings(BaseSettings, extends=True):
    # Default filters of the site: the ones set on its sale channel.
    default_filters: list[ShopinvaderProductFilter] = []
