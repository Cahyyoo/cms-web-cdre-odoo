# -*- coding: utf-8 -*-
from odoo import api, fields, models


class StargatePageVisit(models.Model):
    """Lightweight visit log used to compute the 'Statistik Pengunjung' widget
    shown on the frontend Right Sidebar (hits vs. unique visits, today vs. total).
    One record is logged per page render; a 'hit' is every render, a 'visit'
    is one unique visitor_key (Odoo website tracking cookie/session) per day.
    """
    _name = 'stargate_web.page.visit'
    _description = 'Stargate Web Page Visit Log'
    _order = 'id desc'

    visit_date = fields.Date(string='Tanggal', required=True, index=True, default=fields.Date.context_today)
    url = fields.Char(string='URL')
    visitor_key = fields.Char(string='Visitor Key', index=True, help='Session/cookie identifier used to compute unique visits.')

    @api.model
    def _log_visit(self, request):
        """Log a single page hit. Call from controllers on frontend routes."""
        visitor_key = request.session.sid if request and request.session else False
        self.sudo().create({
            'visit_date': fields.Date.context_today(self),
            'url': request.httprequest.path if request else False,
            'visitor_key': visitor_key,
        })

    @api.model
    def get_stats(self):
        """Return aggregated counters for the sidebar 'Statistik Pengunjung' widget."""
        today = fields.Date.context_today(self)
        Visit = self.sudo()
        hits_today = Visit.search_count([('visit_date', '=', today)])
        hits_total = Visit.search_count([])
        visits_today = len(set(Visit.search([('visit_date', '=', today)]).mapped('visitor_key')))
        visits_total = len(set(Visit.search([]).mapped('visitor_key')))
        return {
            'hits_today': hits_today,
            'hits_total': hits_total,
            'visits_today': visits_today,
            'visits_total': visits_total,
        }
