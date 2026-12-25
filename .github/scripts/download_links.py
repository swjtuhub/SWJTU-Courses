import re
from html import unescape
from urllib.parse import quote


DOWNLOAD_LINK = re.compile(
    r'<a href="(https://raw\.githubusercontent\.com/swjtuhub/SWJTU-Courses/main/[^"]+)">.*?</a>',
)
MIRRORS = (
    "https://gh-proxy.org/",
    "https://ghproxy.net/",
    "https://gh.kejilion.pro/",
)


def on_page_content(html, **kwargs):
    def add_mirrors(match):
        # md-index leaves Unicode filenames and spaces in the original href.
        original_url = quote(unescape(match[1]), safe=":/%")
        links = " ".join(
            f'<a href="{mirror}{original_url}">镜像{number}</a>'
            for number, mirror in enumerate(MIRRORS, start=1)
        )
        return f"{match[0]}（{links}）"

    return DOWNLOAD_LINK.sub(add_mirrors, html)
