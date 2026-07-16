# -*- coding: utf-8 -*-
from odoo import api, fields, models


class StargateStruktural(models.Model):
    _name = 'stargate_web.struktural'
    _description = 'Stargate Web Struktural / Organization Chart'
    _order = 'sequence, id'

    name = fields.Char(string='Nama Staff', required=True)
    position = fields.Char(string='Jabatan', required=True)
    photo = fields.Image(string='Foto', max_width=512, max_height=512)
    sequence = fields.Integer(
        string='Urutan',
        default=10,
        help='Mengatur hierarki atas-bawah pada tampilan struktur organisasi di frontend.',
    )
    active = fields.Boolean(default=True)
