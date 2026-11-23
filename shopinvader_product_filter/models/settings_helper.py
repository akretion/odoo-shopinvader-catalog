# Copyright 2026 Akretion (https://www.akretion.com).
# @author Benoît Guillot <benoit.guillot@akretion.com>
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

from odoo import models

from ..schemas.product_filter import ShopinvaderProductFilter
from ..schemas.settings import Settings


class SettingsHelper(models.AbstractModel):
    _inherit = "shopinvader_api_settings.routers.helper"

    def _get_settings(self) -> Settings:
        settings = super()._get_settings()
        channel = self.fastapi_endpoint.sale_channel_id
        settings.default_filters = [
            ShopinvaderProductFilter.from_attribute(attribute)
            for attribute in (channel._get_shopinvader_filters() if channel else [])
        ]
        return settings
