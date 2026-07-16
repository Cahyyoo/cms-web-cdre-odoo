{
    'name': 'Stargate Web - Company Profile & CMS',
    'version': '17.0.1.0.0',
    'category': 'Website/Website',
    'summary': 'Company Profile & CMS untuk PT Stargate Pasific Resource',
    'description': """
Stargate Web
============
Modul Content Management System (CMS) & Company Profile untuk
PT Stargate Pasific Resource, dibangun di atas Website & Website Blog Odoo 17.

Fitur:
------
* Beranda dengan testimonial dinamis (snippet kustom).
* Sejarah, Struktural (Organization Chart - External Relation), Stakeholder.
* PPM & CSR menggunakan website_blog (blog + tags/kategori).
* Katalog Produk UMKM Binaan dengan tombol pesan via WhatsApp.
* Galeri Souvenir & Penghargaan.
* Sidebar Artikel Populer + Statistik Pengunjung pada halaman artikel.
    """,
    'author': 'PT Stargate Pasific Resource',
    'website': 'https://stargatepasificresource.com',
    'license': 'LGPL-3',
    'depends': ['website', 'website_blog'],
    'data': [
        'security/security.xml',
        'security/ir.model.access.csv',
        'data/website_blog_data.xml',
        'data/website_menu_data.xml',
        'data/website_branding_data.xml',
        'views/backend_views.xml',
        'views/frontend_templates.xml',
        'views/blog_templates.xml',
        'views/snippets.xml',
        'data/website_pages_data.xml',
    ],
    'assets': {
        'web.assets_frontend': [
            'stargate_web/static/src/scss/stargate_web.scss',
            'stargate_web/static/src/js/stargate_clock.js',
        ],
    },
    'installable': True,
    'application': True,
    'post_init_hook': 'post_init_hook',
}
