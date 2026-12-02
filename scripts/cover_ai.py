#!/usr/bin/env python3
# cover_ai.py — 给 AI 生成的氛围底图叠标题排版，输出小红书 3:4 封面
# 用法: python3 cover_ai.py <底图路径> <标题文字> [输出路径]
# 依赖: pip install Pillow；需系统中文字体
import sys, os
from PIL import Image, ImageDraw, ImageFont

FONT_CANDIDATES = [
    # Windows (added for cross-platform use)
    "C:/Windows/Fonts/msyh.ttc",
    "C:/Windows/Fonts/simhei.ttf",
    "/System/Library/Fonts/PingFang.ttc",
    "/System/Library/Fonts/STHeiti Medium.ttc",
    "/System/Library/Fonts/Supplemental/STHeiti Medium.ttc",
    "/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc",
]

def find_font():
    for p in FONT_CANDIDATES:
        if os.path.exists(p):
            return p
    return None

def wrap_text(draw, text, font, max_w):
    lines, line = [], ""
    for ch in text:
        if draw.textlength(line + ch, font=font) <= max_w:
            line += ch
        else:
            lines.append(line); line = ch
    lines.append(line)
    return lines

def main():
    if len(sys.argv) < 3:
        print("用法: python3 cover_ai.py <底图png> <标题> [输出png]")
        sys.exit(1)
    base, title = sys.argv[1], sys.argv[2]
    out = sys.argv[3] if len(sys.argv) > 3 else base.rsplit(".",1)[0] + "_cover.png"
    fp = find_font()
    if not fp:
        print("❌ 未找到中文字体"); sys.exit(1)
    im = Image.open(base).convert("RGB")
    im = im.resize((1080, 1440))
    # 底部暗化
    overlay = Image.new("RGB", (1080,1440), (0,0,0))
    mask = Image.new("L", (1080,1440), 0)
    md = ImageDraw.Draw(mask)
    md.rectangle([0, 1440-560, 1080, 1440], fill=170)
    im = Image.composite(overlay, im, mask)
    d = ImageDraw.Draw(im)
    font = ImageFont.truetype(fp, 66)
    lines = wrap_text(d, title, font, 1080-120)
    y = 1440-560+40
    for ln in lines[-3:]:
        d.text((60, y), ln, font=font, fill=(255,255,255))
        y += 82
    im.save(out)
    print("✅ 封面已生成:", out)

if __name__ == "__main__":
    main()
