# -*- coding: utf-8 -*-
from odoo import api, fields, models


class StargateGallery(models.Model):
    _name = 'stargate_web.gallery'
    _description = 'Stargate Web Gallery (Souvenir & Penghargaan)'
    _order = 'sequence, id desc'

    name = fields.Char(string='Judul', required=True)
    type = fields.Selection(
        [('souvenir', 'Souvenir'), ('penghargaan', 'Penghargaan')],
        string='Tipe',
        required=True,
        default='souvenir',
    )
    image = fields.Image(string='Gambar', required=True, max_width=1600, max_height=1600)
    period = fields.Char(string='Tahun / Periode', help='Khusus digunakan untuk item Souvenir.')
    sequence = fields.Integer(string='Urutan', default=10)
    active = fields.Boolean(default=True)
