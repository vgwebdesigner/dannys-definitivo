# -*- coding: utf-8 -*-
"""Local link check after URL restructure."""
from __future__ import annotations

import http.server
import os
import re
import socketserver
import threading
from pathlib import Path
from urllib.parse import urljoin, urlparse
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError

ROOT = Path(__file__).resolve().parents[1]
PORT = 4188
ORIGIN = f"http://127.0.0.1:{PORT}/"

START = [
    "de/", "it/",
    "de/ueber-mich/", "it/chi-sono/",
    "de/kurse/", "it/corsi/",
    "de/methode/", "it/metodo/",
    "de/pole-dance/", "it/pole-dance/",
    "de/fitness/", "it/fitness/",
    "de/chair-dance/", "it/chair-dance/",
    "de/blog/", "it/blog/",
    "de/kontakt/", "it/contatti/",
    "it/privacy/", "it/cookie/", "it/informazioni-legali/",
    "de/datenschutz/", "de/cookie/", "de/impressum/",
    "index.html", "chi-sono.html", "servizi.html", "it/servizi.html",
    "blog.html", "it/blog.html", "404.html", "it/404.html",
    "sitemap.xml", "robots.txt", "style.css", "nav.js",
]


def serve():
    os.chdir(ROOT)
    handler = http.server.SimpleHTTPRequestHandler
    httpd = socketserver.TCPServer(("127.0.0.1", PORT), handler)
    t = threading.Thread(target=httpd.serve_forever, daemon=True)
    t.start()
    return httpd


def fetch(url):
    req = Request(url, method="GET")
    try:
        with urlopen(req, timeout=8) as r:
            return r.status, r.geturl(), r.read()
    except HTTPError as e:
        return e.code, url, e.read() if e.fp else b""
    except URLError as e:
        return 0, url, str(e).encode()


def main():
    httpd = serve()
    seen = set()
    queue = [urljoin(ORIGIN, s) for s in START]
    broken = []
    ok = 0
    while queue:
        url = queue.pop()
        if url in seen:
            continue
        seen.add(url)
        status, final, body = fetch(url)
        if status != 200:
            broken.append((status, url))
            continue
        ok += 1
        if not url.rstrip("/").endswith((".xml", ".txt", ".css", ".js", ".ico", ".png", ".jpg", ".woff2", ".webmanifest")):
            text = body.decode("utf-8", "replace")
            if url.endswith(".html") is False and "text/html" or True:
                if "<html" in text.lower() or url.endswith("/"):
                    for href in re.findall(r'(?:href|src)="([^"]+)"', text):
                        if href.startswith(("http://", "https://", "mailto:", "tel:", "#", "javascript:")):
                            continue
                        absu = urljoin(url, href)
                        if not absu.startswith(ORIGIN):
                            continue
                        path = urlparse(absu).path
                        if any(path.endswith(ext) for ext in (".png", ".jpg", ".jpeg", ".webp", ".woff2", ".ico", ".svg")):
                            if absu not in seen:
                                queue.append(absu)
                        else:
                            queue.append(absu.split("#")[0])
    httpd.shutdown()
    print("ok", ok, "checked", len(seen), "broken", len(broken))
    for row in broken:
        print("BROKEN", row)


if __name__ == "__main__":
    main()
