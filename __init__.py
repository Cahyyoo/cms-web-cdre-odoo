from . import models
from . import controllers


def _cleanup_default_menus(env):
    """Remove the generic "Home" / "Blog" / "Contact us" menu items that
    website/website_blog create on their own website's menu root.

    They end up as siblings of our own PPM/CSR/Beranda/... entries (see
    data/website_menu_data.xml) on the *existing* website's own per-website
    menu tree, duplicating "Beranda" (both point to "/") and cluttering the
    navbar with a generic "Blog" index our PPM/CSR menu items already cover.
    They have no external ID (created by bootstrap code, not XML data), so
    this is the only way to drop them - and it's the same thing an admin
    would otherwise do by hand in Website > Configuration > Menus.
    """
    website = env.ref('website.default_website', raise_if_not_found=False)
    if not website or not website.menu_id:
        return
    beranda = env.ref('stargate_web.menu_beranda', raise_if_not_found=False)
    stale = website.menu_id.child_id.filtered(
        lambda m: m.url in ('/', '/blog', '/contactus') and m.id != (beranda.id if beranda else None)
    )
    stale.unlink()


def post_init_hook(env):
    _cleanup_default_menus(env)
