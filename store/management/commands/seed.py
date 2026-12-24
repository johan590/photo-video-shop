from io import BytesIO
from django.contrib.auth.models import User
from django.core.files.base import ContentFile
from django.core.management.base import BaseCommand
from PIL import Image, ImageDraw
from store.models import Category, Product, ProductImage

DATA = {
    ("cameras", "Фотокамеры"): [("Canon EOS R50", 72990), ("Sony Alpha A6400", 84990), ("Nikon Z50 II", 89990), ("Fujifilm X-T30 II", 99990)],
    ("lenses", "Объективы"): [("Canon RF 50mm f/1.8", 17990), ("Sony E 35mm f/1.8", 44990), ("Sigma 18-50mm f/2.8", 47990), ("Viltrox 56mm f/1.4", 27990)],
    ("video", "Видео и свет"): [("GoPro HERO13 Black", 39990), ("DJI Osmo Pocket 3", 54990), ("Штатив Ulanzi", 4990), ("Свет Godox SL60", 12990)],
}

def picture(kind, color):
    img = Image.new("RGB", (800, 600), color)
    d = ImageDraw.Draw(img)
    if kind == "lenses":
        for r, c in ((230, "#14212b"), (170, "#3a5366"), (100, "#0b1720"), (30, "#8fb7d1")):
            d.ellipse((400 - r, 300 - r, 400 + r, 300 + r), fill=c)
    else:
        d.rounded_rectangle((140, 180, 660, 470), 35, fill="#14212b")
        d.rectangle((300, 130, 500, 190), fill="#14212b")
        d.ellipse((285, 210, 515, 440), fill="#3a5366", outline="#f2b705", width=10)
    buf = BytesIO()
    img.save(buf, "PNG")
    return ContentFile(buf.getvalue())

class Command(BaseCommand):
    def handle(self, *args, **options):
        for (slug, title), goods in DATA.items():
            cat, _ = Category.objects.get_or_create(slug=slug, defaults={"name": title})
            for n, (name, price) in enumerate(goods):
                p, new = Product.objects.get_or_create(name=name, defaults={"category": cat, "price": price, "stock": 10,
                    "description": f"{name}: надёжный выбор для фото- и видеосъёмки.", "specs": f"Категория: {title}\nГарантия: 1 год"})
                if new:
                    p.image.save(f"{slug}{n}.png", picture(slug, "#d5dee4"))
                    for k, color in enumerate(("#f4d46a", "#9db8c9")):
                        ProductImage(product=p).image.save(f"{slug}{n}_{k}.png", picture(slug, color))
        for login, password, staff in (("admin", "admin12345", True), ("client", "client12345", False)):
            if not User.objects.filter(username=login).exists():
                User.objects.create_user(login, password=password, is_staff=staff, is_superuser=staff)
        self.stdout.write("Готово")
