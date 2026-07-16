# -*- coding: utf-8 -*-
import re
from urllib.parse import quote

from odoo import api, fields, models


class StargateBinaanCategory(models.Model):
    _name = 'stargate_web.binaan.category'
    _description = 'Kategori / Kelompok UMKM Binaan'
    _order = 'sequence, name'

    name = fields.Char(string='Nama Kelompok Binaan', required=True)
    image = fields.Image(string='Foto Kelompok', max_width=1024, max_height=1024)
    description = fields.Text(string='Deskripsi')
    sequence = fields.Integer(string='Urutan', default=10)
    active = fields.Boolean(default=True)
    product_ids = fields.One2many(
        'stargate_web.binaan.product', 'binaan_category_id', string='Produk'
    )
    product_count = fields.Integer(compute='_compute_product_count', string='Jumlah Produk')
    website_menu_id = fields.Many2one(
        'website.menu', string='Website Menu', ondelete='set null', copy=False,
        help='Sub-menu item under the "Binaan" navbar dropdown kept in sync with this category.',
    )

    @api.depends('product_ids')
    def _compute_product_count(self):
        for category in self:
            category.product_count = len(category.product_ids)

    def _get_binaan_menu_parent(self):
        return self.env.ref('stargate_web.menu_binaan_root', raise_if_not_found=False)

    def _sync_website_menu(self):
        """Keep the 'Binaan' navbar dropdown in sync with active categories."""
        parent_menu = self._get_binaan_menu_parent()
        if not parent_menu:
            return
        for category in self:
            if not category.active:
                category.website_menu_id.unlink()
                continue
            vals = {
                'name': category.name,
                'url': '/stargate/binaan/kategori/%d-%s' % (
                    category.id, (category.name or '').lower().replace(' ', '-')
                ),
                'parent_id': parent_menu.id,
                'website_id': parent_menu.website_id.id,
                'sequence': category.sequence,
            }
            if category.website_menu_id:
                category.website_menu_id.write(vals)
            else:
                category.website_menu_id = self.env['website.menu'].create(vals)

    @api.model_create_multi
    def create(self, vals_list):
        categories = super().create(vals_list)
        categories._sync_website_menu()
        return categories

    def write(self, vals):
        res = super().write(vals)
        if {'name', 'sequence', 'active'} & set(vals):
            self._sync_website_menu()
        return res

    def unlink(self):
        menus = self.mapped('website_menu_id')
        res = super().unlink()
        menus.unlink()
        return res


class StargateBinaanProduct(models.Model):
    _name = 'stargate_web.binaan.product'
    _description = 'Produk UMKM Binaan'
    _order = 'sequence, name'

    name = fields.Char(string='Nama Produk', required=True)
    binaan_category_id = fields.Many2one(
        'stargate_web.binaan.category', string='Kategori Binaan', required=True, ondelete='cascade'
    )
    flavor = fields.Char(string='Varian / Rasa')
    image = fields.Image(string='Foto Produk', max_width=1024, max_height=1024)
    wa_number = fields.Char(
        string='Nomor WhatsApp',
        required=True,
        help='Nomor tujuan pemesanan, contoh: 6281234567890 (gunakan format internasional tanpa "+").',
    )
    description = fields.Text(string='Deskripsi Singkat')
    sequence = fields.Integer(string='Urutan', default=10)
    active = fields.Boolean(default=True)
    wa_link = fields.Char(string='Link Pesan WA', compute='_compute_wa_link')

    @api.depends('wa_number', 'name')
    def _compute_wa_link(self):
        for product in self:
            digits = re.sub(r'\D', '', product.wa_number or '')
            if not digits:
                product.wa_link = False
                continue
            message = quote('Halo, saya tertarik dengan produk %s dari kelompok binaan %s.' % (
                product.name or '', product.binaan_category_id.name or ''
            ))
            product.wa_link = 'https://wa.me/%s?text=%s' % (digits, message)
