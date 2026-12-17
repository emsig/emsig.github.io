import time

extensions = [
    'sphinx_design',
    'sphinx.ext.githubpages',
]

# sphinx-design: only the card-header/card-footer directives, no ^^^/+++.
sd_card_legacy_separators = False

templates_path = ['_templates']
source_suffix = '.rst'

description = 'emsig: ElectroMagnetic Simulation in Geophysics'
project = 'emsig'
author = 'The emsig community'
copyright = f'2018-{time.strftime("%Y")}, {author}'

pygments_style = 'friendly'
html_theme = 'pydata_sphinx_theme'

html_static_path = ['_static']
html_logo = '_static/emsig-logo.svg'
html_favicon = '_static/favicon.ico'
html_theme_options = {
    "github_url": "https://github.com/emsig",
    "external_links": [
        {"name": "empymod", "url": "https://empymod.emsig.xyz"},
        {"name": "emg3d", "url": "https://emg3d.emsig.xyz"},
    ],
    # "navbar_start": ["navbar-logo"],
    # "navbar_center": ["navbar-nav"],
    # "navbar_end": ["navbar-icon-links"],
    # "footer_items": ["copyright", "sphinx-version"],
    "secondary_sidebar_items": [],
    "analytics": {
        # The domain you'd like to use for this analytics instance
        "plausible_analytics_domain": "emsig.xyz",
        # The analytics script that is served by Plausible
        "plausible_analytics_url": "https://plausible.io/js/plausible.js",
    },
}
html_file_suffix = '.html'
html_sidebars = {
    "**": [],
}
html_css_files = [
    "style.css",
    "https://cdnjs.cloudflare.com/ajax/libs/font-awesome/4.7.0/css/font-awesome.min.css"
]


# Linkcheck: also check the URLs (href, src) inside raw HTML, such as the
# logos of the related ecosystem. Only for the linkcheck builder.
import re  # noqa: E402

from docutils import nodes  # noqa: E402
from sphinx.transforms.post_transforms import SphinxPostTransform  # noqa: E402


class RawHtmlLinks(SphinxPostTransform):
    builders = ('linkcheck',)
    default_priority = 790  # Before linkcheck's HyperlinkCollector (800).

    def run(self, **kwargs):
        for raw in list(self.document.findall(nodes.raw)):
            if 'html' not in raw.get('format', '').split():
                continue
            urls = re.findall(
                r'''(?:href|src)\s*=\s*["']?(https?://[^"'\s>]+)''',
                raw.astext(),
            )
            for url in urls:
                ref = nodes.reference('', '', refuri=url)
                ref.source, ref.line = raw.source, raw.line
                raw.parent.insert(raw.parent.index(raw) + 1, ref)


def setup(app):
    app.add_post_transform(RawHtmlLinks)
