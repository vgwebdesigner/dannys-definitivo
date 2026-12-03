from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
n = 0
for p in ROOT.rglob("*.html"):
    if ".git" in p.parts:
        continue
    t = p.read_text(encoding="utf-8")
    if "location.replace" in t and "noindex" not in t:
        t = t.replace(
            "<title>Redirect</title>",
            '<meta name="robots" content="noindex, follow">\n  <title>Redirect</title>',
        )
        p.write_text(t, encoding="utf-8")
        n += 1
print("stubs", n)
