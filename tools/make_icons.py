#!/usr/bin/env python3
"""Draw the site's icon set and social preview images.

Everything here is plain geometry and text drawn with Pillow, so the icons can
be regenerated on any machine:

  easyqr/img/favicon.ico          16/32/48/64 px
  easyqr/img/favicon-16.png
  easyqr/img/favicon-32.png
  easyqr/img/apple-touch-icon.png 180 px (full teal plate, iOS applies its mask)
  easyqr/img/icon-192.png
  easyqr/img/icon-512.png
  easyqr/img/og-en.png            1200x630
  easyqr/img/og-ar.png            1200x630 (right-to-left text)

Run: python3 tools/make_icons.py
Needs: pillow, arabic-reshaper, python-bidi, and network access the first time
to fetch the two Noto fonts (cached under tools/.fonts, never committed).
"""
import pathlib
import urllib.request

from PIL import Image, ImageDraw, ImageFont

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "easyqr" / "img"
FONTS = pathlib.Path(__file__).resolve().parent / ".fonts"

TEAL = (15, 118, 110)
TEAL_DARK = (17, 94, 89)
TEXT = (17, 24, 39)
MUTED = (71, 85, 105)
BORDER = (220, 229, 227)
BG = (245, 250, 249)
WHITE = (255, 255, 255)
MINT = (232, 246, 243)

LATIN_URL = "https://raw.githubusercontent.com/googlefonts/noto-fonts/main/hinted/ttf/NotoSans/NotoSans-Bold.ttf"
ARABIC_URL = "https://raw.githubusercontent.com/googlefonts/noto-fonts/main/hinted/ttf/NotoNaskhArabic/NotoNaskhArabic-Bold.ttf"

# The mark, in the same 32-unit grid as the inline SVG favicon in the pages.
MARK = [
    (4.0, 4.0, 9.0, 2.0),
    (19.0, 4.0, 9.0, 2.0),
    (4.0, 19.0, 9.0, 2.0),
    (19.0, 19.0, 4.5, 1.0),
    (25.5, 25.5, 2.5, 0.6),
]


def font(url: str, name: str) -> pathlib.Path:
    FONTS.mkdir(parents=True, exist_ok=True)
    path = FONTS / name
    if not path.exists():
        print(f"  fetching {name}")
        urllib.request.urlretrieve(url, path)
    return path


def mark(size: int, pad: float = 0.16) -> Image.Image:
    """White blocks on the brand teal, super-sampled so the edges stay clean."""
    scale = 8
    px = size * scale
    image = Image.new("RGBA", (px, px), (0, 0, 0, 0))
    draw = ImageDraw.Draw(image)
    draw.rounded_rectangle((0, 0, px - 1, px - 1), radius=int(px * 0.22), fill=TEAL)
    inset = px * pad
    unit = (px - inset * 2) / 32.0
    for x, y, w, r in MARK:
        left = inset + x * unit
        top = inset + y * unit
        draw.rounded_rectangle(
            (left, top, left + w * unit, top + w * unit),
            radius=max(1, int(r * unit * 0.6)),
            fill=WHITE,
        )
    return image.resize((size, size), Image.LANCZOS)


def rtl(text: str) -> str:
    """Arabic needs its letters joined and its visual order resolved."""
    try:
        import arabic_reshaper
        from bidi.algorithm import get_display
        return get_display(arabic_reshaper.reshape(text))
    except Exception:
        return text


def og_card(lang: str, latin: pathlib.Path, arabic: pathlib.Path) -> Image.Image:
    """A centred card: it reads the same way in either direction, so the
    Arabic preview is genuinely right-to-left without a mirrored layout."""
    width, height = 1200, 630
    image = Image.new("RGB", (width, height), BG)

    glow = Image.new("RGB", (width, height), BG)
    gdraw = ImageDraw.Draw(glow)
    gdraw.ellipse((150, -300, 1050, 330), fill=MINT)
    image = Image.blend(image, glow, 0.9)
    draw = ImageDraw.Draw(image)

    margin = 44
    draw.rounded_rectangle(
        (margin, margin, width - margin, height - margin),
        radius=30, fill=WHITE, outline=BORDER, width=2,
    )

    is_ar = lang == "ar"
    title = rtl("مولّد رموز QR مجاني") if is_ar else "Free QR Code Generator"
    sub = rtl("واي فاي، منيو، واتساب، رابط، بريد") if is_ar else "WiFi · Menu · WhatsApp · URL · Email"
    trust = rtl("مجاني، بلا تسجيل، بلا علامة مائية") if is_ar else "Free · No signup · No watermark · Works in your browser"
    host = "qr-generator-5ti.pages.dev"

    latin_title = ImageFont.truetype(str(latin), 56)
    latin_sub = ImageFont.truetype(str(latin), 30)
    latin_small = ImageFont.truetype(str(latin), 25)
    ar_title = ImageFont.truetype(str(arabic), 66)
    ar_sub = ImageFont.truetype(str(arabic), 36)
    ar_small = ImageFont.truetype(str(arabic), 30)
    host_font = ImageFont.truetype(str(latin), 24)

    centre = width // 2
    badge_size = 148
    badge = mark(badge_size)
    image.paste(badge, (centre - badge_size // 2, 96), badge)

    if is_ar:
        draw.text((centre, 300), title, font=ar_title, fill=TEXT, anchor="mm")
        draw.text((centre, 378), sub, font=ar_sub, fill=TEAL_DARK, anchor="mm")
        draw.text((centre, 446), trust, font=ar_small, fill=MUTED, anchor="mm")
        draw.text((centre, 512), host, font=host_font, fill=MUTED, anchor="mm")
    else:
        draw.text((centre, 296), title, font=latin_title, fill=TEXT, anchor="mm")
        draw.text((centre, 372), sub, font=latin_sub, fill=TEAL_DARK, anchor="mm")
        draw.text((centre, 446), trust, font=latin_small, fill=MUTED, anchor="mm")
        draw.text((centre, 512), host, font=host_font, fill=MUTED, anchor="mm")

    return image


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    latin = font(LATIN_URL, "NotoSans-Bold.ttf")
    arabic = font(ARABIC_URL, "NotoNaskhArabic-Bold.ttf")

    # favicon.ico carries its own sizes so every old browser finds one it likes.
    mark(64).save(OUT / "favicon.ico", sizes=[(16, 16), (32, 32), (48, 48), (64, 64)])
    for size in (16, 32, 180, 192, 512):
        if size == 180:
            name = "apple-touch-icon.png"
        elif size <= 32:
            name = "favicon-%d.png" % size
        else:
            name = "icon-%d.png" % size
        # iOS and Android both mask the icon, so keep the plate full-bleed and
        # the glyph inside the safe area.
        mark(size, pad=0.22 if size >= 180 else 0.16).save(OUT / name)
        print("  img/%s %dx%d" % (name, size, size))

    og_card("en", latin, arabic).save(OUT / "og-en.png", optimize=True)
    og_card("ar", latin, arabic).save(OUT / "og-ar.png", optimize=True)
    print("  img/og-en.png 1200x630")
    print("  img/og-ar.png 1200x630")


if __name__ == "__main__":
    main()
