# -*- coding: utf-8 -*-
from odoo import api, fields, models


class StargateTestimonial(models.Model):
    _name = 'stargate_web.testimonial'
    _description = 'Stargate Web Testimonial'
    _order = 'sequence, id'

    name = fields.Char(string='Nama Tokoh', required=True)
    title = fields.Char(string='Jabatan')
    quote = fields.Text(string='Isi Testimonial', required=True)
    image = fields.Image(string='Foto Profil', max_width=512, max_height=512)
    sequence = fields.Integer(string='Urutan', default=10)
    active = fields.Boolean(default=True)
