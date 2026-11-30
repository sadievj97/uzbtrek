"""The link preview image (Open Graph) for every page: brand/social-card.svg, rendered to brand/social-card.png.

It looks like the home page banner, as the owner asked (Nov 2026): the yellow band with the khatam watermark, the
"AMBASSADOR PROGRAM" label, the headline "Become an Uzbekistan Trek Ambassador" with "Uzbekistan Trek" as white letters with a
navy outline and shadow, and uzbekistantrek.com under it. No photo of people. Everything is centered inside the middle
600 px, because some sites (LinkedIn's "Add media", for one) crop the preview to a square.

Run from the repository root:  python3 shared/social_card.py   writes brand/social-card.svg
Then render the PNG at 1200 x 630 in a browser, for example with Playwright:
    page.set_viewport_size(1200, 630); page.goto("file://.../brand/social-card.svg"); page.screenshot(path="brand/social-card.png")
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import logos  # noqa: E402
import motion_parts as MP  # noqa: E402

W, H = 1200, 630
NAVY, YELLOW, WHITE = "#1C3166", "#FBB617", "#FFFFFF"
FONT = "archivo-latin-900-normal"
STRETCH = 1.08      # the site's headings are set a little wider (font-stretch); the outlines are widened to match
SAFE = 600          # the widest line must fit the central square


def line(text, size, tracking, baseline, stretch=STRETCH):
    """Outline of one centered line: (path d, transform, ink width after stretching)."""
    d, w, b = logos.text_outline(text, FONT, size, tracking=tracking)
    ink = (b[2] - b[0]) * stretch
    x0 = W / 2 - (b[0] + b[2]) / 2
    d, w, b = logos.text_outline(text, FONT, size, tracking=tracking, x0=x0, baseline=baseline)
    return d, f"translate({W / 2} 0) scale({stretch} 1) translate({-W / 2} 0)", ink


def card():
    size, pitch = 68, 66                        # headline size and line spacing
    pill_h, link_size = 44, 26
    cap = logos.cap_height(FONT, size)
    block = pill_h + 24 + cap + 3 * pitch + 40 + logos.cap_height(FONT, link_size) + 12
    top = (H - 12 - block) / 2                  # centered above the 12 px band at the bottom

    parts = []
    # label: "AMBASSADOR PROGRAM" in a navy pill
    d, tf, ink = line("AMBASSADOR PROGRAM", 20, 1.6, top + pill_h / 2 + logos.cap_height(FONT, 20) / 2, stretch=1.0)
    pw = ink + 44
    parts.append(f'<rect x="{W / 2 - pw / 2:.1f}" y="{top:.1f}" width="{pw:.1f}" height="{pill_h}" rx="{pill_h / 2}" fill="{NAVY}"/>'
                 f'<path fill="{WHITE}" transform="{tf}" d="{d}"/>')
    # headline, four lines; "UZBEKISTAN" and "TREK" as the white sticker (outline and hard shadow), the rest navy
    base = top + pill_h + 24 + cap
    stroke, shadow = 0.07 * size, 0.06 * size
    widest = 0
    for i, (text, sticker) in enumerate([("BECOME AN", False), ("UZBEKISTAN", True), ("TREK", True), ("AMBASSADOR", False)]):
        d, tf, ink = line(text, size, 0.4, base + i * pitch)
        widest = max(widest, ink)
        if sticker:
            parts.append(f'<g transform="translate({shadow:.1f} {shadow:.1f})"><path transform="{tf}" d="{d}" fill="{NAVY}" '
                         f'stroke="{NAVY}" stroke-width="{stroke:.1f}" stroke-linejoin="round"/></g>'
                         f'<path transform="{tf}" d="{d}" fill="{WHITE}" stroke="{NAVY}" stroke-width="{stroke:.1f}" '
                         f'stroke-linejoin="round" paint-order="stroke fill"/>')
        else:
            parts.append(f'<path transform="{tf}" d="{d}" fill="{NAVY}"/>')
    # the link under it, underlined
    lb = base + 3 * pitch + 40 + logos.cap_height(FONT, link_size)
    d, tf, ink = line("uzbekistantrek.com", link_size, 1.2, lb, stretch=1.0)
    parts.append(f'<path fill="{NAVY}" transform="{tf}" d="{d}"/>'
                 f'<rect x="{W / 2 - ink / 2:.1f}" y="{lb + 10:.1f}" width="{ink:.1f}" height="3" fill="{NAVY}"/>')
    assert widest <= SAFE and pw <= SAFE, "keep the text inside the central square"

    # background: yellow, the khatam watermark, faded toward the middle as on the site's yellow bands
    bg = (f'<defs><pattern id="wm" width="160" height="160" patternUnits="userSpaceOnUse" x="{W / 2 + 80}" y="0">'
          f'<image href="{MP.watermark_uri()}" width="160" height="160"/></pattern>'
          f'<radialGradient id="fade" cx="50%" cy="50%" r="50%" gradientTransform="translate(0.5 0.5) scale(1 1.26) translate(-0.5 -0.5)">'
          f'<stop offset="0.30" stop-color="{YELLOW}"/><stop offset="0.62" stop-color="{YELLOW}" stop-opacity="0.55"/>'
          f'<stop offset="1" stop-color="{YELLOW}" stop-opacity="0"/></radialGradient></defs>'
          f'<rect width="{W}" height="{H}" fill="{YELLOW}"/><rect width="{W}" height="{H}" fill="url(#wm)"/>'
          f'<rect width="{W}" height="{H}" fill="url(#fade)"/><rect y="{H - 12}" width="{W}" height="12" fill="{NAVY}"/>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" '
            f'aria-label="Become an Uzbekistan Trek Ambassador. uzbekistantrek.com">{bg}{"".join(parts)}</svg>\n')


if __name__ == "__main__":
    out = os.path.join(HERE, "..", "brand", "social-card.svg")
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(card())
    print("wrote", os.path.normpath(out))
