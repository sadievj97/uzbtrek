"""The link preview image (Open Graph) for every page: brand/social-card.svg, rendered to brand/social-card.png.

A neutral card, as the owner asked (Nov 2026): the khatam star, "UZBEKISTAN TREK" and the web address on navy, with no people,
so LinkedIn, WhatsApp, Telegram and others show the same image for every page in both languages. Everything sits inside the
central 630 x 630 square, because some sites (LinkedIn's "Add media", for one) crop the preview to a square.

Run from the repository root:  python3 shared/social_card.py   writes brand/social-card.svg
Then render the PNG at 1200 x 630 in any browser, for example with Playwright:
    page.set_viewport_size(1200, 630); page.goto("file://.../brand/social-card.svg"); page.screenshot(path="brand/social-card.png")
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import logos  # noqa: E402

W, H = 1200, 630
NAVY, YELLOW, WHITE = "#1C3166", "#FBB617", "#FFFFFF"
FONT = "archivo-latin-900-normal"


def centered(text, size, tracking, baseline, color):
    d, w, b = logos.text_outline(text, FONT, size, tracking=tracking)
    x0 = W / 2 - (b[0] + b[2]) / 2          # center the ink, not the advance width
    d, w, b = logos.text_outline(text, FONT, size, tracking=tracking, x0=x0, baseline=baseline)
    return f'<path fill="{color}" d="{d}"/>', b


def card():
    star = 160                                  # the star mark, 160 px square
    star_svg = logos.star_shapes(YELLOW, NAVY, x=W / 2 - star / 2, y=148, s=star / 48)
    word, wb = centered("UZBEKISTAN TREK", 52, 2.8, 400, WHITE)
    site, sb = centered("uzbekistantrek.com", 24, 1.4, 452, YELLOW)
    assert wb[2] - wb[0] <= 600 and sb[2] - sb[0] <= 600, "keep the text inside the central square"
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Uzbekistan Trek">'
            f'<rect width="{W}" height="{H}" fill="{NAVY}"/>'
            f'<rect y="{H - 12}" width="{W}" height="12" fill="{YELLOW}"/>'
            f'{star_svg}{word}{site}</svg>\n')


if __name__ == "__main__":
    out = os.path.join(HERE, "..", "brand", "social-card.svg")
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(card())
    print("wrote", os.path.normpath(out))
