"""Render 1080x1350 branded cards from posts.json (code-rendered, text always exact)."""
import json
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1350
M = 72  # margin
FONT_DIR = "/usr/share/fonts/opentype/inter/"
BG = (13, 25, 43)
PANEL = (22, 40, 64)
WHITE = (240, 245, 250)
MUTED = (150, 172, 196)
ACCENT = {"HOUSING": (245, 166, 35), "MONEY": (52, 211, 153), "EXPLAINER": (96, 165, 250), "YOUR TAKE": (244, 114, 182)}
BRAND = "JASON CADIEUX"
HANDLE = "@jasoncadieuxofficial"


def F(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


def wrap(draw, text, font, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=font) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def fit_lines(draw, text, name, size, max_w, max_lines, min_size):
    while size >= min_size:
        f = F(name, size)
        lines = wrap(draw, text, f, max_w)
        if len(lines) <= max_lines:
            return f, lines
        size -= 4
    f = F(name, min_size)
    return f, wrap(draw, text, f, max_w)


def draw_lines(draw, lines, font, x, y, fill, gap=1.18):
    lh = int(font.size * gap)
    for ln in lines:
        draw.text((x, y), ln, font=font, fill=fill)
        y += lh
    return y


def money_label(v, fmt):
    if fmt == "money_plain":
        return f"${v:,.2f}" if v % 1 else f"${v:,.0f}"
    return f"${v:,.0f}/mo"


def render(p, out_dir, y0=136):
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    acc = ACCENT.get(p["tag"], (96, 165, 250))

    # accent strip + top bar
    d.rectangle([0, 0, W, 10], fill=acc)
    d.text((M, 52), BRAND, font=F("Inter-ExtraBold.otf", 28), fill=WHITE, spacing=4)
    tag_f = F("Inter-Bold.otf", 24)
    tw = d.textlength(p["tag"], font=tag_f)
    d.rounded_rectangle([W - M - tw - 36, 44, W - M, 92], radius=24, fill=acc)
    d.text((W - M - tw - 18, 54), p["tag"], font=tag_f, fill=BG)

    # headline
    y = y0
    hf, hl = fit_lines(d, p["headline"], "InterDisplay-ExtraBold.otf", 68, W - 2 * M, 3, 52)
    y = draw_lines(d, hl, hf, M, y, WHITE, 1.12) + 20

    # big number
    bf = F("InterDisplay-Black.otf", 176)
    while d.textlength(p["big"], font=bf) > W - 2 * M and bf.size > 100:
        bf = F("InterDisplay-Black.otf", bf.size - 8)
    d.text((M - 6, y - 10), p["big"], font=bf, fill=acc)
    bb = d.textbbox((M - 6, y - 10), p["big"], font=bf)
    y = bb[3] + 18
    lf, ll = fit_lines(d, p["label"], "Inter-Medium.otf", 32, W - 2 * M, 2, 26)
    y = draw_lines(d, ll, lf, M, y, MUTED, 1.2) + 28

    # visual: bars or chips
    if p.get("bars"):
        mx = max(b[1] for b in p["bars"])
        bar_w = W - 2 * M
        for i, bar in enumerate(p["bars"]):
            lab, v = bar[0], bar[1]
            sign = bar[2] if len(bar) > 2 else ""
            lab_f = F("Inter-SemiBold.otf", 28)
            val = sign + money_label(v, p.get("bar_fmt"))
            d.text((M, y), lab, font=lab_f, fill=WHITE)
            vw = d.textlength(val, font=F("Inter-Bold.otf", 30))
            d.text((W - M - vw, y - 2), val, font=F("Inter-Bold.otf", 30), fill=WHITE)
            y += 42
            w = max(int(bar_w * (v / mx)), 40)
            col = (239, 83, 80) if sign == "-" else (acc if (sign == "+" or i == len(p["bars"]) - 1) else (70, 96, 128))
            d.rounded_rectangle([M, y, M + w, y + 30], radius=15, fill=col)
            y += 52
        y += 6
    elif p.get("chips"):
        cf = F("Inter-SemiBold.otf", 27)
        x = M
        for c in p["chips"]:
            cw = d.textlength(c, font=cf) + 40
            if x + cw > W - M:
                x = M
                y += 64
            d.rounded_rectangle([x, y, x + cw, y + 50], radius=25, outline=acc, width=2)
            d.text((x + 20, y + 10), c, font=cf, fill=WHITE)
            x += cw + 14
        y += 80

    # meaning panel
    mf, ml = fit_lines(d, p["meaning"], "Inter-SemiBold.otf", 36, W - 2 * M - 64, 4, 28)
    ph = 70 + len(ml) * int(mf.size * 1.25) + 24
    d.rounded_rectangle([M, y, W - M, y + ph], radius=24, fill=PANEL)
    d.text((M + 32, y + 26), "WHAT IT MEANS FOR YOU", font=F("Inter-Bold.otf", 22), fill=acc)
    draw_lines(d, ml, mf, M + 32, y + 64, WHITE, 1.25)
    y += ph + 22

    # footer: note + source + handle
    foot_top = H - 150
    if p.get("note"):
        nf, nl = fit_lines(d, p["note"], "Inter-Regular.otf", 21, W - 2 * M, 3, 18)
        ny = foot_top - len(nl) * int(nf.size * 1.3) - 6
        ny = max(ny, y)
        draw_lines(d, nl, nf, M, ny, MUTED, 1.3)
    d.line([M, H - 112, W - M, H - 112], fill=(40, 62, 92), width=2)
    sf, sl = fit_lines(d, p["source"], "Inter-Medium.otf", 24, W - 2 * M - 300, 2, 19)
    draw_lines(d, sl, sf, M, H - 90, MUTED, 1.25)
    hw = d.textlength(HANDLE, font=F("Inter-SemiBold.otf", 24))
    d.text((W - M - hw, H - 90), HANDLE, font=F("Inter-SemiBold.otf", 24), fill=WHITE)

    path = os.path.join(out_dir, f"{p['id']}.png")
    img.save(path, optimize=True)
    return path, y


if __name__ == "__main__":
    posts = json.load(open("../samples/posts.json"))
    for p in posts:
        _, bottom = render(p, "../samples")
        note_h = 0 if not p.get("note") else 90
        free = (H - 170 - note_h) - bottom
        y0 = 136 + max(0, int(free * 0.45))
        path, y = render(p, "../samples", y0)
        print(path, "y0=", y0, "bottom=", y)
