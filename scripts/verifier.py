"""Contrôle du site généré, sans dépendance ni requête réseau."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit
import tomllib

root = Path("public")
config = tomllib.loads(Path("hugo.toml").read_text())
prefix = urlsplit(config["baseURL"]).path
restaurants = {"braise": "www.lestisons.fr", "reflet": "www.restaurant-hyacinthe.fr"}
show = "etincelle"
route = "https://maps.google.com/maps?q=Th%C3%A9%C3%A2tre+le+Preo+de+Saint-Riquier"
cards = {*restaurants, show}


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.meta = {}
        self.links = []
        self.times = []
        self.feed(path.read_text())
        self.close()

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "meta":
            self.meta[a.get("name")] = a.get("content")
        if tag == "time":
            self.times.append(a["datetime"])
        if tag == "a":
            self.links.append(a["href"])
        if tag in ("script", "link", "img"):
            path = a.get("src") or a["href"]
            assert path.startswith(prefix) and (root / path.removeprefix(prefix)).stat().st_size, path


assert {p.parent for p in root.rglob("*.html")} == {root, *(root / c for c in cards)}
assert not list(root.rglob("*.xml"))
for slug in ["", *cards]:
    path = root / slug / "index.html"
    page = Page(path)
    assert "noindex" in page.meta["robots"] and page.meta["referrer"] == "no-referrer"
    if not slug:
        assert not page.links
        continue
    links = [urlsplit(link) for link in page.links]
    assert all(url.scheme in ("https", "tel") for url in links)
    source = path.read_text()
    if slug == show:
        assert page.links == [route] and "Itinéraire vers le théâtre" in source
        assert source.count("Nickel") == 1 and "Mélodie Fontaine" in source
        assert page.times == ["2027-06-05T20:30:00+02:00"]
        assert "Samedi 5 juin 2027" in source and "à 20 h 30" in source
        assert "Théâtre Le Préô" in source and "Saint-Riquier" in source
        assert "€" not in source and "id=duo" not in source
    else:
        assert sum(url.hostname == restaurants[slug] for url in links) == 2
        assert any(url.scheme == "tel" for url in links)
        assert str(config["params"]["montant"]) + "&nbsp;€" in source and "id=duo" in source
    assert all(other not in source for other in cards - {slug})
    print(f"{slug} OK")
for name in ["script", "serif", "sans"]:
    assert (root / "fonts" / (name + ".woff2")).read_bytes().startswith(b"wOF2")
