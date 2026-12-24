from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter

ROOT = Path(__file__).resolve().parent
CSS = """
:root{--ink:#121a2b;--bg:#f6f5f2;--card:#fff;--accent:#ffb400;--muted:#687086;--line:#e6e3dc}
*{box-sizing:border-box}body{margin:0;font-family:"Segoe UI",system-ui,sans-serif;background:var(--bg);color:var(--ink);line-height:1.6}
.wrap{max-width:1200px;margin:auto;padding:20px}a{color:inherit;text-decoration:none}a:hover{color:#a86b00}img{max-width:100%;display:block;border-radius:12px}
header{background:var(--card);border-bottom:1px solid var(--line);position:sticky;top:0;z-index:5}header .wrap{padding-block:14px}
.bar,nav{display:flex;gap:24px;align-items:center;flex-wrap:wrap}.bar{justify-content:space-between}nav a,nav .link{font-weight:600}
.logo{font-size:26px;font-weight:800;display:flex;gap:10px;align-items:center}
.logo::before{content:"";width:30px;height:30px;border-radius:50%;background:radial-gradient(circle,var(--ink) 0 5px,var(--accent) 6px 9px,var(--ink) 10px)}
footer{background:var(--ink);color:#c9cfdd;margin-top:56px}footer .wrap{padding-block:36px}
h1{font-size:36px;line-height:1.15;margin:12px 0 20px}h2{font-size:26px;margin:48px 0 18px}
input,select,textarea{font:inherit;padding:10px 14px;border:1px solid var(--line);border-radius:10px;background:#fff;max-width:100%}
button,.btn{font:inherit;font-weight:700;background:var(--accent);color:var(--ink);border:0;border-radius:10px;padding:11px 22px;cursor:pointer;display:inline-block}
button:hover,.btn:hover{filter:brightness(1.08);color:var(--ink)}.link{background:none;padding:0;border-radius:0;color:inherit}.burger{display:none}
.hero{background:radial-gradient(circle at 82% 50%,#121a2b 0 46px,#ffb400 48px 56px,#38486b 58px 100px,#27344f 102px 150px,#1b253b 152px 200px,transparent 202px),linear-gradient(120deg,#121a2b,#202d4a);color:#fff;padding:96px 56px;border-radius:24px}
.hero h1{font-size:52px;max-width:560px;margin:0 0 12px}.hero p{color:#c9cfdd;max-width:460px;margin:0 0 28px}
.chips,.thumbs{display:flex;gap:14px;flex-wrap:wrap}
.chips a{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:28px;font-size:20px;font-weight:700;flex:1 1 220px;border-bottom:4px solid var(--accent)}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:22px;align-content:start}
.grid>p{background:var(--card);border-radius:16px;padding:24px;margin:0;color:var(--muted)}.grid>p b{color:var(--ink);font-size:18px}
.card{background:var(--card);border:1px solid var(--line);padding:14px;border-radius:18px;display:flex;flex-direction:column;gap:10px}
.card:hover{border-color:var(--accent)}.card img{aspect-ratio:4/3;object-fit:cover}.card h3{margin:10px 0 0;font-size:17px;min-height:54px;line-height:1.5}
.card>b{font-size:22px}.card button{width:100%}
.split{display:grid;grid-template-columns:260px 1fr;gap:28px;align-items:start}
aside form,.narrow,.order,.row{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:20px}
aside label{display:block;margin-bottom:14px;font-weight:600}aside input:not([type=checkbox]),aside select{width:100%}
.two{display:grid;grid-template-columns:1fr 1fr;gap:40px}.thumbs{margin-top:14px}.thumbs img{width:100px;cursor:pointer}
.narrow{max-width:460px;margin-bottom:20px}.narrow input:not([type=checkbox]),.narrow textarea,.narrow select{width:100%}
.order,.row{margin-bottom:12px}.row{display:flex;justify-content:space-between;gap:12px;align-items:center;flex-wrap:wrap}.row input{width:64px;text-align:center}
.message{background:#fff4d6;border-radius:12px;padding:14px}
.scroll{overflow-x:auto}table{width:100%;border-collapse:collapse;background:var(--card);margin-top:14px}td{padding:12px;border-bottom:1px solid var(--line)}
@media(max-width:760px){.burger{display:inline-block}nav,aside{display:none;width:100%}nav.open{display:flex;flex-direction:column;align-items:flex-start}aside.open{display:block}.split,.two{grid-template-columns:1fr}.hero{padding:44px 22px;background:linear-gradient(150deg,#121a2b,#27344f)}.hero h1{font-size:32px}h1{font-size:28px}}
"""
DARK, BODY, GOLD, GLASS = "#121a2b", "#27344f", "#ffb400", "#7fa6d6"

def draw(kind, bg):
    img = Image.new("RGB", (800, 600), bg)
    shadow = Image.new("L", img.size, 0)
    ImageDraw.Draw(shadow).ellipse((180, 480, 620, 540), fill=90)
    img.paste("#8a8f9c", mask=shadow.filter(ImageFilter.GaussianBlur(18)))
    d = ImageDraw.Draw(img)
    box = lambda xy, c, r=24: d.rounded_rectangle(xy, r, fill=c)
    def lens(x, y, size):
        for k, c in ((1, DARK), (.82, BODY), (.55, "#0a0f1c"), (.3, "#35507a")):
            d.ellipse((x - size * k, y - size * k, x + size * k, y + size * k), fill=c)
        d.ellipse((x - size * .18, y - size * .18, x, y), fill=GLASS)
    if kind == "camera":
        box((300, 120, 500, 220), DARK); box((140, 180, 660, 490), DARK, 40); box((165, 220, 250, 460), BODY)
        lens(415, 340, 140); d.ellipse((580, 210, 610, 240), fill=GOLD)
    elif kind == "lens":
        lens(400, 310, 215); d.arc((225, 135, 575, 485), 200, 340, fill=GOLD, width=8)
    elif kind == "gopro":
        box((180, 150, 620, 480), DARK, 45); box((215, 190, 365, 300), "#35507a", 16); lens(475, 310, 110)
    elif kind == "osmo":
        box((345, 250, 455, 520), DARK, 40); box((380, 180, 420, 270), BODY, 8); box((300, 70, 500, 200), DARK, 36)
        lens(400, 135, 52); box((370, 290, 430, 360), "#35507a", 8); d.ellipse((380, 400, 420, 440), fill=GOLD)
    elif kind == "tripod":
        for x in (230, 400, 570):
            d.line((400, 250, x, 520), fill=DARK, width=22)
        box((370, 160, 430, 270), BODY, 10); box((320, 100, 480, 160), DARK, 14); d.ellipse((385, 190, 415, 220), fill=GOLD)
    else:
        d.line((400, 350, 400, 520), fill=DARK, width=26); box((260, 500, 540, 530), DARK, 12)
        box((220, 90, 580, 370), DARK, 40); box((250, 120, 550, 340), "#ffe39a", 24)
    return img

assert (ROOT / "manage.py").exists(), "Положите upgrade.py в папку photoshop, рядом с manage.py"
(ROOT / "static/css/style.css").write_text(CSS, encoding="utf-8")
count = 0
for folder in ("products", "gallery"):
    for f in (ROOT / "media" / folder).glob("*.png"):
        name = f.stem
        kind = "camera" if name.startswith("cameras") else "lens" if name.startswith("lenses") else \
            next((k for n, k in enumerate(("gopro", "osmo", "tripod", "light")) if name.startswith(f"video{n}")), None)
        if kind:
            bg = "#f3ead3" if "_0" in name else "#dde5ee" if "_1" in name else "#eceae5"
            draw(kind, bg).save(f)
            count += 1
print("Готово. Обновлено картинок:", count)
