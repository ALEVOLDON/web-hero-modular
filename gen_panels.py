"""
Paint high-resolution eurorack faceplates + screens with PIL.
Features exact 3D CAD dimensions, radial dial ticks, vector-grade typography,
and realistic anodized brushed aluminum texture.
"""
from __future__ import annotations

import math
import os
from PIL import Image, ImageDraw, ImageFilter, ImageFont

from module_spec import MODULES

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "textures")
os.makedirs(OUT, exist_ok=True)

H = 2048  # High-resolution 2048px height
FONT_DIR = r"C:\Windows\Fonts"


def font(name, size):
    candidates = (
        name,
        "segoeuib.ttf",
        "segoeui.ttf",
        "arialbd.ttf",
        "arial.ttf",
        "consola.ttf",
        "consolab.ttf",
    )
    for fn in candidates:
        path = os.path.join(FONT_DIR, fn)
        if os.path.isfile(path):
            try:
                return ImageFont.truetype(path, size)
            except Exception:
                continue
    return ImageFont.load_default()


F_TITLE = font("segoeuib.ttf", 56)
F_TITLE_COMPACT = font("segoeuib.ttf", 44)
F_MODEL = font("segoeui.ttf", 24)
F_HP = font("segoeuib.ttf", 26)
F_BRAND = font("segoeuib.ttf", 19)
F_KNOB_MAIN = font("segoeuib.ttf", 28)
F_KNOB_SUB = font("segoeui.ttf", 20)
F_JACK = font("segoeuib.ttf", 24)
F_TICK = font("segoeui.ttf", 18)
F_MICRO = font("segoeui.ttf", 19)


def aluminum_texture(w, h):
    """Anodized matte dark brushed aluminum texture with subtle vertical grain."""
    img = Image.new("RGBA", (w, h), (18, 20, 26, 255))
    px = img.load()
    for y in range(h):
        grain_y = (y % 4 == 0) * 3 + ((y * 7) % 11 == 0) * 2
        for x in range(w):
            noise = ((x * 19 + y * 23) ^ (x * y * 7)) & 7
            val = 18 + noise + grain_y
            px[x, y] = (val, val + 2, val + 5, 255)
    return img


def draw_dial_ticks(draw, cx, cy, r_inner, r_outer, num_ticks=11, accent=(255, 255, 255), angle_span=270):
    """Draw radial graduation tick marks spanning 270 degrees (-135 to +135 deg)."""
    start_angle = -135
    step = angle_span / (num_ticks - 1)
    
    # Arc trail under the ticks
    bbox = (cx - r_outer - 4, cy - r_outer - 4, cx + r_outer + 4, cy + r_outer + 4)
    draw.arc(bbox, start=start_angle - 90, end=start_angle + angle_span - 90, fill=(*accent[:3], 60), width=2)

    for i in range(num_ticks):
        deg = start_angle + i * step
        rad = math.radians(deg - 90)
        
        is_major = (i == 0 or i == num_ticks - 1 or i == (num_ticks - 1) // 2)
        r_in = r_inner - (4 if is_major else 0)
        r_out = r_outer + (6 if is_major else 0)
        
        x1 = cx + r_in * math.cos(rad)
        y1 = cy + r_in * math.sin(rad)
        x2 = cx + r_out * math.cos(rad)
        y2 = cy + r_out * math.sin(rad)
        
        col = (*accent[:3], 240) if is_major else (140, 150, 168, 170)
        w = 3 if is_major else 2
        draw.line([(x1, y1), (x2, y2)], fill=col, width=w)
        
        # Min / Max / Center dot markers
        if is_major:
            r_dot = r_out + 12
            dx = cx + r_dot * math.cos(rad)
            dy = cy + r_dot * math.sin(rad)
            draw.ellipse((dx - 3, dy - 3, dx + 3, dy + 3), fill=(*accent[:3], 240))


def draw_screw_countersink(draw, sx, sy, accent):
    """Subtle M3 mounting screw countersink ring matching the physical CAD hole."""
    draw.ellipse((sx - 24, sy - 24, sx + 24, sy + 24), outline=(45, 52, 64, 180), width=2)
    draw.ellipse((sx - 18, sy - 18, sx + 18, sy + 18), fill=(12, 14, 18, 220), outline=(*accent[:3], 100), width=1)
    draw.ellipse((sx - 12, sy - 12, sx + 12, sy + 12), fill=(6, 8, 10, 255))


def paint_panel(spec):
    # 8HP -> 640px for H=2048 (exact 1:1 aspect ratio with Eurorack dimensions 128.5mm x 5.08mm*HP)
    w = int((spec["hp"] / 8.0) * 640)
    img = aluminum_texture(w, H)
    d = ImageDraw.Draw(img, "RGBA")
    ac = tuple(int(c * 255) for c in spec["accent"])

    def uv_to_px(u, v):
        x = int(u * (w - 1))
        y = int((1.0 - v) * (H - 1))
        return x, y

    # 1. Top and bottom rail accent borders
    d.rectangle((0, 0, w, 14), fill=ac)
    d.rectangle((0, H - 14, w, H), fill=ac)
    d.rectangle((0, 14, w, 18), fill=(*ac, 90))
    d.rectangle((0, H - 18, w, H - 14), fill=(*ac, 90))

    # 2. Side bevel hairline highlights
    d.line([(1, 0), (1, H)], fill=(*ac, 120), width=2)
    d.line([(w - 2, 0), (w - 2, H)], fill=(*ac, 120), width=2)

    # 3. Mounting Screws (exact CAD coordinates: 7.5mm from left/right, 3.0mm from top/bottom)
    screw_u_left = 0.75 / (spec["hp"] * 0.508)
    screw_x_l, screw_y_t = uv_to_px(screw_u_left, 12.55 / 12.85)
    screw_x_r, screw_y_b = uv_to_px(1.0 - screw_u_left, 0.30 / 12.85)

    screws = [
        (screw_x_l, screw_y_t),
        (screw_x_r, screw_y_t),
        (screw_x_l, screw_y_b),
        (screw_x_r, screw_y_b),
    ]
    for sx, sy in screws:
        draw_screw_countersink(d, sx, sy, ac)

    # 4. Header Section - Positioned comfortably below top screw zone (Y: 80..170)
    title = spec["title"]
    model = spec.get("model", f"MG-{spec['id']}")
    is_compact = (spec["hp"] <= 6)
    f_t = F_TITLE_COMPACT if is_compact else F_TITLE

    if is_compact:
        tw = d.textlength(title, font=f_t)
        d.text((w // 2 - tw // 2, 82), title, font=f_t, fill=ac)
        mw = d.textlength(model, font=F_MODEL)
        d.text((w // 2 - mw // 2, 134), model, font=F_MODEL, fill=(130, 145, 165))
        d.line([(24, 168), (w - 24, 168)], fill=(*ac, 80), width=2)
    else:
        title_x = 48
        d.text((title_x, 78), title, font=f_t, fill=ac)
        
        hp_str = f"{spec['hp']}HP"
        hp_w = d.textlength(hp_str, font=F_HP)
        badge_x = w - hp_w - 48
        d.rounded_rectangle((badge_x - 8, 80, badge_x + hp_w + 8, 114), 6, fill=(28, 32, 42), outline=(*ac, 180), width=2)
        d.text((badge_x, 83), hp_str, font=F_HP, fill=(210, 220, 235))
        
        d.text((title_x, 136), "MODULAR GENESIS", font=F_BRAND, fill=(110, 128, 148))
        model_w = d.textlength(model, font=F_MODEL)
        d.text((w - model_w - 48, 136), model, font=F_MODEL, fill=(130, 145, 165))
        d.line([(24, 168), (w - 24, 168)], fill=(*ac, 80), width=2)

    # 5. OLED Screen Bezel & Silkscreen Framing
    if spec.get("screen"):
        s_info = spec["screen"]
        sx_mid, sy_mid = uv_to_px(s_info["u"], s_info["v"])
        sw_px = int(s_info["w"] * w)
        sh_px = int(s_info["h"] * H)
        box = (
            sx_mid - sw_px // 2 - 4,
            sy_mid - sh_px // 2 - 4,
            sx_mid + sw_px // 2 + 4,
            sy_mid + sh_px // 2 + 4,
        )
        # Deep dark recessed background for physical glass screen
        d.rounded_rectangle(box, 10, fill=(6, 8, 12), outline=(*ac, 180), width=2)

    # 6. LEDs & Step Indicators
    for li, led in enumerate(spec.get("leds", [])):
        cx, cy = uv_to_px(led["u"], led["v"])
        r = 14
        d.ellipse((cx - r - 4, cy - r - 4, cx + r + 4, cy + r + 4), fill=(18, 20, 26), outline=(80, 90, 105), width=2)
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(*ac, 160), outline=(*ac, 240), width=2)
        if spec["id"] == "CLK":
            step_lbl = str(li + 1)
            sw = d.textlength(step_lbl, font=F_MICRO)
            d.text((cx - sw / 2, cy + r + 6), step_lbl, font=F_MICRO, fill=(160, 175, 195))

    # 7. Knobs & Potentiometer Silkscreen
    for k in spec.get("knobs", []):
        cx, cy = uv_to_px(k["u"], k["v"])
        is_large = (k.get("size") == "large")
        
        r_inner = 88 if is_large else 68
        r_outer = 112 if is_large else 88
        num_ticks = 13 if is_large else 11
        
        # Recessed socket ring
        d.ellipse((cx - r_inner - 6, cy - r_inner - 6, cx + r_inner + 6, cy + r_inner + 6), fill=(12, 14, 18), outline=(*ac, 140), width=2)
        d.ellipse((cx - r_inner, cy - r_inner, cx + r_inner, cy + r_inner), fill=(8, 10, 14), outline=(40, 46, 56), width=2)
        
        # Radial Dial graduations
        draw_dial_ticks(d, cx, cy, r_inner + 6, r_outer, num_ticks, ac)
        
        # Main label & Unit placement
        lbl = k.get("label", k["key"])
        unit = k.get("unit", "")
        font_main = F_KNOB_MAIN
        lw = d.textlength(lbl, font=font_main)
        
        if k["key"] == "CUT":
            d.text((cx - lw / 2, cy - r_outer - 58), lbl, font=font_main, fill=(235, 242, 252))
            if unit:
                uw = d.textlength(unit, font=F_KNOB_SUB)
                d.text((cx - uw / 2, cy + r_outer + 36), unit, font=F_KNOB_SUB, fill=(*ac, 220))
        elif k["key"] == "FREQ":
            d.text((cx - lw / 2, cy - r_outer - 58), lbl, font=font_main, fill=(235, 242, 252))
            if unit:
                uw = d.textlength(unit, font=F_KNOB_SUB)
                d.text((cx - uw / 2, cy + r_outer + 36), unit, font=F_KNOB_SUB, fill=(*ac, 220))
        elif k["key"] in ("A", "D") and spec["id"] == "ENV":
            d.text((cx - lw / 2, cy - r_outer - 52), lbl, font=font_main, fill=(235, 242, 252))
            if unit:
                uw = d.textlength(unit, font=F_KNOB_SUB)
                d.text((cx - uw / 2, cy + r_outer + 32), unit, font=F_KNOB_SUB, fill=(*ac, 220))
        else:
            d.text((cx - lw / 2, cy + r_outer + 36), lbl, font=font_main, fill=(235, 242, 252))
            if unit:
                uw = d.textlength(unit, font=F_KNOB_SUB)
                d.text((cx - uw / 2, cy + r_outer + 68), unit, font=F_KNOB_SUB, fill=(*ac, 220))

    # 8. Jacks (Eurorack Standard)
    jacks_list = spec.get("jacks", [])
    has_multiple_rows = len(jacks_list) > 3 and any(j["v"] > 0.16 for j in jacks_list)
    
    for j in jacks_list:
        cx, cy = uv_to_px(j["u"], j["v"])
        r = 34
        is_out = (j.get("type") == "out")
        
        d.ellipse((cx - r - 4, cy - r - 4, cx + r + 4, cy + r + 4), fill=(10, 12, 16), outline=(*ac, 160) if is_out else (90, 100, 115), width=2)
        
        hex_pts = []
        for a in range(6):
            ang = math.radians(a * 60)
            hex_pts.append((cx + (r + 2) * math.cos(ang), cy + (r + 2) * math.sin(ang)))
        d.polygon(hex_pts, outline=(*ac, 140) if is_out else (75, 84, 96), fill=(14, 16, 22))
        
        d.ellipse((cx - r + 4, cy - r + 4, cx + r - 4, cy + r - 4), fill=(6, 7, 10), outline=(*ac, 220) if is_out else (120, 132, 148), width=2)
        
        if is_out:
            d.ellipse((cx - 10, cy - 10, cx + 10, cy + 10), fill=(*ac, 90))
        
        lbl = j["label"]
        lw = d.textlength(lbl, font=F_JACK)
        
        if has_multiple_rows and j["v"] > 0.16:
            label_y = cy - r - 38
        else:
            label_y = cy + r + 26
            
        d.text((cx - lw / 2, label_y), lbl, font=F_JACK, fill=(245, 248, 255) if is_out else (180, 195, 212))

    # 9. Faders (MIX)
    if spec.get("faders"):
        for f in spec["faders"]:
            cx, _ = uv_to_px(f["u"], 0.5)
            _, top_y = uv_to_px(f["u"], f["v_top"])
            _, bot_y = uv_to_px(f["u"], f["v_bot"])
            
            d.rounded_rectangle((cx - 8, top_y, cx + 8, bot_y), 6, fill=(8, 10, 14), outline=(60, 68, 80), width=2)
            d.line([(cx, top_y + 8), (cx, bot_y - 8)], fill=(20, 24, 32), width=4)
            
            for step_i, db_label in enumerate(["+6", "0", "-6", "-12", "-inf"]):
                ty = top_y + step_i * (bot_y - top_y) / 4
                d.line([(cx - 20, ty), (cx - 10, ty)], fill=(120, 130, 145), width=2)
                d.line([(cx + 10, ty), (cx + 20, ty)], fill=(120, 130, 145), width=2)
                if cx < w * 0.3:
                    d.text((cx - 54, ty - 10), db_label, font=F_MICRO, fill=(110, 125, 140))
            
            ch_lbl = f["label"]
            d.rounded_rectangle((cx - 18, bot_y + 16, cx + 18, bot_y + 48), 6, fill=(24, 28, 36), outline=(*ac, 180), width=2)
            cw = d.textlength(ch_lbl, font=F_JACK)
            d.text((cx - cw / 2, bot_y + 18), ch_lbl, font=F_JACK, fill=ac)

    # 10. Module Custom Decorative Schematics
    if spec["id"] == "ENV":
        mid_y = 1010
        curve_box = (w // 2 - 110, mid_y - 25, w // 2 + 110, mid_y + 25)
        pts = [
            (curve_box[0], curve_box[3]),
            (curve_box[0] + 50, curve_box[1]),
            (curve_box[0] + 100, curve_box[1] + 25),
            (curve_box[0] + 160, curve_box[1] + 25),
            (curve_box[2], curve_box[3]),
        ]
        d.line(pts, fill=(*ac, 200), width=3)
        d.text((w // 2 - 50, mid_y - 52), "ADSR ENVELOPE", font=F_MICRO, fill=(140, 155, 175))
    
    elif spec["id"] == "FLT":
        mid_y = 1070
        d.text((w // 2 - 58, mid_y - 45), "-24dB / OCT", font=F_MICRO, fill=(*ac, 220))
        d.arc((w // 2 - 80, mid_y - 20, w // 2 + 80, mid_y + 60), start=180, end=330, fill=(*ac, 180), width=3)

    elif spec["id"] == "RND":
        cx, cy = w // 2, 1195
        d.rounded_rectangle((cx - 100, cy - 35, cx + 100, cy + 35), 8, fill=(12, 14, 20), outline=(*ac, 120), width=2)
        st_pts = [
            (cx - 85, cy + 18), (cx - 55, cy + 18),
            (cx - 55, cy - 14), (cx - 25, cy - 14),
            (cx - 25, cy + 8),  (cx + 5, cy + 8),
            (cx + 5, cy - 22),  (cx + 35, cy - 22),
            (cx + 35, cy + 4),  (cx + 85, cy + 4)
        ]
        d.line(st_pts, fill=(*ac, 180), width=2)
        d.text((cx - 45, cy - 60), "SAMPLE & HOLD", font=F_MICRO, fill=(150, 165, 185))

    elif spec["id"] == "LFO":
        d.text((130 - 15, 1680), "/\\", font=F_KNOB_MAIN, fill=(*ac, 180))
        d.text((350 - 15, 1680), "[]", font=F_KNOB_MAIN, fill=(*ac, 180))

    img = img.filter(ImageFilter.SMOOTH_MORE)
    path = os.path.join(OUT, f"panel_{spec['id']}.png")
    img.save(path, "PNG", compress_level=6)
    return path


def paint_screens():
    """Paint crisp high-contrast OLED screen textures matching exact 3D aspect ratios."""
    # 1. VCO Scope: CAD glass dx=0.028, dz=0.018 -> 1.55:1 aspect ratio
    img1 = Image.new("RGBA", (1024, 658), (2, 5, 10, 255))
    d1 = ImageDraw.Draw(img1)
    for gx in range(0, 1024, 64):
        d1.line([(gx, 0), (gx, 658)], fill=(12, 22, 34, 255), width=1)
    for gy in range(0, 658, 64):
        d1.line([(0, gy), (1024, gy)], fill=(12, 22, 34, 255), width=1)
    d1.line([(0, 329), (1024, 329)], fill=(28, 48, 75, 255), width=2)
    d1.line([(512, 0), (512, 658)], fill=(28, 48, 75, 255), width=2)
    
    pts = []
    for x in range(1024):
        t = x / 1023
        y = 329 + 150 * math.sin(t * math.tau * 3.0) + 50 * math.sin(t * math.tau * 7.0)
        pts.append((x, y))
    d1.line(pts, fill=(255, 130, 20, 80), width=12)
    d1.line(pts, fill=(255, 180, 60, 255), width=4)
    
    f_scr = font("consola.ttf", 40)
    d1.text((36, 32), "VCO 1: MORPH SAW->SQR", font=f_scr, fill=(255, 170, 40, 240))
    d1.text((36, 580), "FREQ: 440.00 Hz   1V/OCT", font=f_scr, fill=(140, 180, 220, 210))
    img1.save(os.path.join(OUT, "screen_wave.png"), "PNG")

    # 2. CLK Sequencer: CAD glass dx=0.036, dz=0.018 -> 2.0:1 aspect ratio
    img2 = Image.new("RGBA", (1024, 512), (2, 5, 10, 255))
    d2 = ImageDraw.Draw(img2)
    f_scr2 = font("consola.ttf", 36)
    d2.text((36, 28), "8-STEP CHASE SEQUENCER", font=f_scr2, fill=(40, 240, 190, 240))
    for i in range(8):
        x = 48 + i * 118
        h = 80 + (i * 41 + 29) % 220
        is_active = (i == 2)
        fill_col = (50, 255, 200, 255) if is_active else (18, 80, 70, 200)
        border_col = (110, 255, 230, 255) if is_active else (38, 125, 105, 220)
        d2.rounded_rectangle((x, 430 - h, x + 92, 430), 8, fill=fill_col, outline=border_col, width=3)
        d2.text((x + 34, 442), str(i + 1), font=f_scr2, fill=(200, 240, 230) if is_active else (80, 120, 110))
    img2.save(os.path.join(OUT, "screen_steps.png"), "PNG")

    # 3. VIS FFT Analyzer: CAD glass dx=0.038, dz=0.026 -> 1.46:1 aspect ratio
    img3 = Image.new("RGBA", (1024, 700), (2, 5, 10, 255))
    d3 = ImageDraw.Draw(img3)
    for gy in range(0, 700, 64):
        d3.line([(0, gy), (1024, gy)], fill=(12, 24, 38, 255), width=1)
    f_scr3 = font("consola.ttf", 38)
    d3.text((36, 30), "24-BAND FFT SPECTRUM ANALYZER", font=f_scr3, fill=(40, 220, 255, 240))
    for i in range(24):
        x = 42 + i * 39
        h = int(70 + 440 * math.exp(-((i - 7) ** 2) / 36) + (i * 17) % 60)
        d3.rounded_rectangle((x, 600 - h, x + 28, 600), 4, fill=(20, 195, 255, 220), outline=(90, 235, 255, 255), width=2)
        d3.rectangle((x, 600 - h - 14, x + 28, 600 - h - 8), fill=(255, 240, 120, 255))
    d3.text((36, 630), "L: -12.4 dB   R: -14.1 dB   THD: 0.02%", font=font("consola.ttf", 32), fill=(120, 170, 210))
    img3.save(os.path.join(OUT, "screen_spec.png"), "PNG")


def main():
    print("Generating high-resolution Eurorack panel textures...")
    for spec in MODULES:
        p = paint_panel(spec)
        print("Generated:", p)
    paint_screens()
    print("Successfully generated all panel and screen textures.")


if __name__ == "__main__":
    main()
