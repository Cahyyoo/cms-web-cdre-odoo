# -*- coding: utf-8 -*-
from odoo import http
from odoo.http import request


class StargateWebsite(http.Controller):
    """Frontend controllers for PT Stargate Pasific Resource company profile / CMS pages."""

    # ------------------------------------------------------------
    # Helpers
    # ------------------------------------------------------------
    def _get_sidebar_values(self, limit=8):
        """Build the values used by the Right Sidebar (Artikel Populer +
        Statistik Pengunjung) shown on article/news pages.

        Returns a dict meant to be merged into the QWeb rendering values of
        any page that uses the 'stargate_web.layout_two_columns' template.
        The 'stargate_web.sidebar_popular_articles' template also falls back
        to querying this data itself, so it keeps working when injected into
        pages we do not control (e.g. website_blog's own controller).
        """
        popular_articles = request.env['blog.post'].sudo().search(
            [('website_published', '=', True)], order='visits desc', limit=limit
        )
        visitor_stats = request.env['stargate_web.page.visit'].sudo().get_stats()
        return {
            'popular_articles': popular_articles,
            'visitor_stats': visitor_stats,
        }

    def _log_visit(self):
        request.env['stargate_web.page.visit'].sudo()._log_visit(request)

    # ------------------------------------------------------------
    # Sejarah & Stakeholder
    # ------------------------------------------------------------
    @http.route(['/stargate/sejarah'], type='http', auth='public', website=True, sitemap=True)
    def stargate_sejarah(self, **kwargs):
        self._log_visit()
        return request.render('stargate_web.page_sejarah', {})

    @http.route(['/stargate/stakeholder'], type='http', auth='public', website=True, sitemap=True)
    def stargate_stakeholder(self, **kwargs):
        self._log_visit()
        return request.render('stargate_web.page_stakeholder', {})

    # ------------------------------------------------------------
    # Struktural (Organization Chart - External Relation)
    # ------------------------------------------------------------
    @http.route(['/stargate/struktural'], type='http', auth='public', website=True, sitemap=True)
    def stargate_struktural(self, **kwargs):
        self._log_visit()
        struktural_list = request.env['stargate_web.struktural'].sudo().search([])
        return request.render('stargate_web.page_struktural', {'struktural_list': struktural_list})

    # ------------------------------------------------------------
    # Binaan (UMKM catalog)
    # ------------------------------------------------------------
    @http.route([
        '/stargate/binaan',
        '/stargate/binaan/kategori/<model("stargate_web.binaan.category"):category>',
    ], type='http', auth='public', website=True, sitemap=True)
    def stargate_binaan(self, category=None, **kwargs):
        self._log_visit()
        Category = request.env['stargate_web.binaan.category'].sudo()
        categories = Category.search([])
        domain = [('binaan_category_id', '=', category.id)] if category else []
        products = request.env['stargate_web.binaan.product'].sudo().search(domain)
        values = self._get_sidebar_values()
        values.update({
            'categories': categories,
            'current_category': category,
            'products': products,
        })
        return request.render('stargate_web.page_binaan', values)

    # ------------------------------------------------------------
    # Souvenir & Penghargaan (Gallery)
    # ------------------------------------------------------------
    @http.route(['/stargate/souvenir'], type='http', auth='public', website=True, sitemap=True)
    def stargate_souvenir(self, **kwargs):
        self._log_visit()
        gallery_items = request.env['stargate_web.gallery'].sudo().search([('type', '=', 'souvenir')])
        values = self._get_sidebar_values()
        values.update({'gallery_items': gallery_items, 'gallery_type': 'souvenir'})
        return request.render('stargate_web.page_gallery', values)

    @http.route(['/stargate/penghargaan'], type='http', auth='public', website=True, sitemap=True)
    def stargate_penghargaan(self, **kwargs):
        self._log_visit()
        gallery_items = request.env['stargate_web.gallery'].sudo().search([('type', '=', 'penghargaan')])
        values = self._get_sidebar_values()
        values.update({'gallery_items': gallery_items, 'gallery_type': 'penghargaan'})
        return request.render('stargate_web.page_gallery', values)

    # ------------------------------------------------------------
    # Search (navbar search bar)
    # ------------------------------------------------------------
    @http.route(['/search'], type='http', auth='public', website=True, sitemap=False)
    def stargate_search(self, q='', **kwargs):
        self._log_visit()
        query = (q or '').strip()
        results = request.env['blog.post'].sudo().search(
            [('website_published', '=', True), ('name', 'ilike', query)],
            order='post_date desc', limit=20,
        ) if query else request.env['blog.post']
        return request.render('stargate_web.page_search', {'query': query, 'results': results})
