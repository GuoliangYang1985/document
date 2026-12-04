# -*- coding: utf-8 -*-
from PIL import Image, ImageDraw, ImageFont
import os
import random

ROOT = r"D:\test\relativity\cover"
SRC = os.path.join(ROOT, "A_classic_academic_book_cover__2026-12-04T12-25-12.png")
FRONT_PNG = os.path.join(ROOT, "理论测量的边界_封面_正面.png")
FRONT_PDF = os.path.join(ROOT, "理论测量的边界_封面_正面.pdf")
FRONT_A4_PNG = os.path.join(ROOT, "front-cover-a4.png")
FRONT_A4_PDF = os.path.join(ROOT, "front-cover-a4.pdf")
BACK_A4_PNG = os.path.join(ROOT, "back-cover-a4.png")
BACK_A4_PDF = os.path.join(ROOT, "back-cover-a4.pdf")
SPREAD_PNG = os.path.join(ROOT, "理论测量的边界_封皮_全包.png")
SPREAD_PDF = os.path.join(ROOT, "理论测量的边界_封皮_全包.pdf")

W, H = 1800, 2700
NAVY = (12, 39, 58)
NAVY_2 = (16, 47, 67)
IVORY = (239, 228, 205)
GOLD = (190, 154, 92)
RED = (184, 61, 51)
TEAL = (116, 165, 166)
MUTED = (196, 190, 171)

FONT_TITLE = r"C:\Windows\Fonts\STZHONGS.TTF"
FONT_SERIF = r"C:\Windows\Fonts\STSONG.TTF"
FONT_SANS = r"C:\Windows\Fonts\msyh.ttc"

def font(path, size, index=0):
    return ImageFont.truetype(path, size, index=index)

def text_width(draw, s, f, tracking=0):
    if not s:
        return 0
    return sum(draw.textlength(c, font=f) for c in s) + tracking * (len(s) - 1)

def centered_tracking(draw, y, s, f, fill, tracking=0, stroke=0, stroke_fill=None):
    tw = text_width(draw, s, f, tracking)
    x = (W - tw) / 2
    for c in s:
        if stroke:
            draw.text((x, y), c, font=f, fill=fill, stroke_width=stroke, stroke_fill=stroke_fill)
        else:
            draw.text((x, y), c, font=f, fill=fill)
        x += draw.textlength(c, font=f) + tracking
    return tw

def left_tracking(draw, x, y, s, f, fill, tracking=0):
    for c in s:
        draw.text((x, y), c, font=f, fill=fill)
        x += draw.textlength(c, font=f) + tracking
    return x

def wrap_cn(draw, s, f, max_width, tracking=0):
    lines, cur = [], ""
    for c in s:
        trial = cur + c
        if text_width(draw, trial, f, tracking) <= max_width or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = c
    if cur:
        lines.append(cur)
    return lines

def make_front():
    base = Image.open(SRC).convert("RGB").resize((W, H), Image.Resampling.LANCZOS)
    # 用统一的深蓝文字区覆盖右下角平台水印，避免局部复制产生拼接痕迹。
    footer = Image.new("RGB", (W, H - 2300), (10, 35, 52))
    fd = ImageDraw.Draw(footer)
    random.seed(21)
    for _ in range(1400):
        x = random.randint(0, W - 1)
        y = random.randint(0, H - 2301)
        fd.line((x, y, x + random.randint(2, 8), y), fill=(18, 47, 65), width=1)
    base.paste(footer, (0, 2300))

    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)

    # 顶部与底部细金线，构成经典学术装帧的横向秩序。
    d.line((180, 110, W - 180, 110), fill=GOLD + (190,), width=3)
    d.line((180, H - 110, W - 180, H - 110), fill=GOLD + (150,), width=2)

    # 上标签，仅保留未被红线覆盖的学科名
    f_label = font(FONT_SANS, 34, 0)
    centered_tracking(d, 160, "理论物理", f_label, GOLD + (255,), tracking=10)

    # 书名
    f_title = font(FONT_TITLE, 138)
    centered_tracking(d, 250, "理论测量的边界", f_title, IVORY + (255,), tracking=14,
                      stroke=1, stroke_fill=(6, 24, 36, 180))

    # 书名下方装饰线与红色菱形
    d.line((430, 455, W - 430, 455), fill=GOLD + (220,), width=3)
    cx, cy = W / 2, 455
    d.polygon([(cx, cy - 12), (cx + 12, cy), (cx, cy + 12), (cx - 12, cy)],
              fill=RED + (255,))

    # 作者；副题与版本按封面红线要求删除，版本信息改放内封页
    f_author = font(FONT_TITLE, 62)
    centered_tracking(d, 2355, "杨国梁　著", f_author, IVORY + (255,), tracking=8)

    out = Image.alpha_composite(base.convert("RGBA"), layer).convert("RGB")
    out.save(FRONT_PNG, "PNG", dpi=(300, 300))
    out.save(FRONT_PDF, "PDF", resolution=300.0)
    return out

def make_spread(front):
    spine_w = 180
    total_w = W * 2 + spine_w
    spread = Image.new("RGB", (total_w, H), NAVY)
    d = ImageDraw.Draw(spread)

    # 封底：深蓝底 + 极简几何线
    back = Image.new("RGB", (W, H), NAVY_2)
    bd = ImageDraw.Draw(back)
    # 细微纸纹以短横线模拟，不抢文字
    import random
    random.seed(12)
    for _ in range(900):
        x = random.randint(60, W - 60)
        y = random.randint(60, H - 60)
        bd.line((x, y, x + random.randint(2, 9), y), fill=(24, 57, 76), width=1)
    # 对角光锥线
    bd.line((180, 1560, 900, 780), fill=(56, 103, 116), width=2)
    bd.line((900, 780, 1620, 1560), fill=(56, 103, 116), width=2)
    bd.line((180, 780, 900, 1560), fill=(94, 75, 63), width=2)
    bd.line((900, 1560, 1620, 780), fill=(94, 75, 63), width=2)
    bd.ellipse((840, 720, 960, 840), outline=GOLD, width=2)
    bd.ellipse((890, 770, 910, 790), fill=RED)

    # 封底文字
    f_back_title = font(FONT_TITLE, 68)
    f_back_label = font(FONT_SANS, 32, 0)
    f_body = font(FONT_SERIF, 42)
    left_tracking(bd, 190, 170, "内容提要", f_back_label, GOLD, tracking=8)
    bd.line((190, 240, W - 190, 240), fill=GOLD, width=2)
    bd.text((190, 290), "理论测量的边界", font=f_back_title, fill=IVORY)

    blurb = (
        "本书考察恒速参数 K 由常数推广为时空上的场以后，"
        "运动学、几何与波动力学之间的关系。全书保留坐标变换的线性性、"
        "相对性原理与群结构，不预先指定 K 的数值；伽利略变换与洛伦兹变换"
        "因而被看作同一个群族的两个取值。"
    )
    lines = wrap_cn(bd, blurb, f_body, W - 380, tracking=1)
    y = 430
    for line in lines:
        left_tracking(bd, 190, y, line, f_body, IVORY, tracking=1)
        y += 74
    bd.line((190, H - 300, W - 190, H - 300), fill=GOLD, width=2)
    left_tracking(bd, 190, H - 250, "运动学　几何　波动力学", f_back_label, MUTED, tracking=6)

    spread.paste(back, (0, 0))

    # 书脊
    sd = ImageDraw.Draw(spread)
    sd.rectangle((W, 0, W + spine_w, H), fill=(9, 32, 48))
    sd.line((W + 8, 0, W + 8, H), fill=GOLD, width=2)
    sd.line((W + spine_w - 8, 0, W + spine_w - 8, H), fill=GOLD, width=2)
    f_spine = font(FONT_TITLE, 58)
    s = "理论测量的边界"
    y = 360
    for c in s:
        wch = sd.textlength(c, font=f_spine)
        sd.text((W + (spine_w - wch) / 2, y), c, font=f_spine, fill=IVORY)
        y += 92
    f_spine_author = font(FONT_SERIF, 34)
    y = H - 420
    for c in "杨国梁":
        wch = sd.textlength(c, font=f_spine_author)
        sd.text((W + (spine_w - wch) / 2, y), c, font=f_spine_author, fill=GOLD)
        y += 56

    # 封面
    spread.paste(front, (W + spine_w, 0))
    spread.save(SPREAD_PNG, "PNG", dpi=(300, 300))
    spread.save(SPREAD_PDF, "PDF", resolution=300.0)
    return spread

def _to_a4(img, png_path, pdf_path):
    # 由 6×9 英寸画面居中裁切为 A4 比例，供 PDF 整页插入。
    aw, ah = 2480, 3508
    scaled_h = int(H * aw / W)
    scaled = img.resize((aw, scaled_h), Image.Resampling.LANCZOS)
    y0 = (scaled_h - ah) // 2
    a4 = scaled.crop((0, y0, aw, y0 + ah))
    a4.save(png_path, "PNG", dpi=(300, 300))
    a4.save(pdf_path, "PDF", resolution=300.0)
    return a4

def make_a4(front):
    return _to_a4(front, FRONT_A4_PNG, FRONT_A4_PDF)

def make_back_a4(spread):
    # 全包稿左侧 W 宽即封底；裁出后按与正面相同的规则居中裁为 A4 收尾页。
    back = spread.crop((0, 0, W, H))
    return _to_a4(back, BACK_A4_PNG, BACK_A4_PDF)

if __name__ == "__main__":
    f = make_front()
    s = make_spread(f)
    a = make_a4(f)
    b = make_back_a4(s)
    print("front:", FRONT_PNG, Image.open(FRONT_PNG).size)
    print("front A4:", FRONT_A4_PNG, a.size)
    print("spread:", SPREAD_PNG, Image.open(SPREAD_PNG).size)
    print("back A4:", BACK_A4_PNG, b.size)
