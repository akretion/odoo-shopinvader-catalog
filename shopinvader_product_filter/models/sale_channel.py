# Copyright 2026 Akretion (https://www.akretion.com).
# @author Benoît Guillot <benoit.guillot@akretion.com>
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

from odoo import models


class SaleChannel(models.Model):
    _name = "sale.channel"
    _inherit = ["sale.channel", "shopinvader.filter.mixin"]
