#!/usr/bin/env python3
# make_cover.py — 小红书 2x2 拼图封面生成器
# 用法:
#   实拍: python3 make_cover.py --folder ~/Desktop/山猪图片 --out 封面.png \
#           --title "山猪迷路" --sub "都江堰南桥店" --desc "把蓝眼泪框进阳台" --style gold
#   AI图: python3 make_cover.py --images a.png b.png c.png d.png --out 封面.png \
#           --title "桔子酒店" --sub "郴州裕后里店" --desc "下楼就是千年古街" --style gold
# 说明: 4张图拼 2x2 (1080x1440)，居中暗遮罩 + 粗体描边字（gold=金字 / white=白字）。
import sys, os, argparse
from PIL import Image, ImageDraw, ImageFont, ImageEnhance

CANVAS_W, CANVAS_H = 1080, 1440
CW, CH = CANVAS_W // 2, CANVAS_H // 2

def load_font(sz):
    for p in [  # Windows paths added for cross-platform use
              ("C:/Windows/Fonts/msyh.ttc", 0),
              ("C:/Windows/Fonts/simhei.ttf", 0),
              ("/System/Library/Fonts/PingFang.ttc", 0),
              ("/System/Library/Fonts/STHeiti Medium.ttc", 0),
              ("/System/Library/Fonts/Hiragino Sans GB.ttc", 0)]:
        if os.path.exists(p[0]):
            try:
                return ImageFont.truetype(p[0], sz, index=p[1])
            except Exception:
                continue
    return ImageFont.load_default()

def crop(img, tw, th):
    w, h = img.size
    sr, dr = w / h, tw / th
    if sr > dr:
        nh = h; nw = int(h * dr)
        img = img.crop(((w - nw) // 2, 0, (w - nw) // 2 + nw, nh))
    else:
        nw = w; nh = int(w / dr)
        img = img.crop((0, (h - nh) // 2, nw, (h - nh) // 2 + nh))
    return img.resize((tw, th), Image.LANCZOS)

def stroke(d, pos, t, f, fill, sc, sw):
    x, y = pos
    for dx in range(-sw, sw + 1):
        for dy in range(-sw, sw + 1):
            if dx * dx + dy * dy <= sw * sw:
                d.text((x + dx, y + dy), t, font=f, fill=sc)
    d.text(pos, t, font=f, fill=fill)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--folder", default=None, help="实拍照片文件夹（自动取前4张图片）")
    ap.add_argument("--images", nargs="*", default=[], help="4张图路径（AI 生成时用）")
    ap.add_argument("--out", required=True, help="输出封面路径")
    ap.add_argument("--title", default="", help="主标题（如酒店名）")
    ap.add_argument("--sub", default="", help="副标题")
    ap.add_argument("--desc", default="", help="说明文字（副标题下方）")
    ap.add_argument("--style", default="gold", choices=["gold", "white"], help="文字风格")
    args = ap.parse_args()

    # 收集图片
    paths = []
    if args.folder:
        exts = (".jpg", ".jpeg", ".png", ".JPG", ".PNG", ".webp")
        for f in sorted(os.listdir(args.folder)):
            if f.endswith(exts):
                paths.append(os.path.join(args.folder, f))
            if len(paths) >= 4:
                break
    paths += args.images
    if len(paths) < 1:
        print("❌ 没有可用图片"); sys.exit(1)
    while len(paths) < 4:
        paths.append(paths[-1])  # 不足4张时循环补齐
    paths = paths[:4]

    cells = []
    for p in paths:
        c = crop(Image.open(p).convert("RGB"), CW, CH)
        c = ImageEnhance.Brightness(c).enhance(1.08)
        c = ImageEnhance.Contrast(c).enhance(1.06)
        cells.append(c)

    cv = Image.new("RGB", (CANVAS_W, CANVAS_H))
    for i, c in enumerate(cells):
        cv.paste(c, ((i % 2) * CW, (i // 2) * CH))

    # 居中椭圆暗遮罩，提升文字清晰度
    ov = Image.new("RGBA", (CANVAS_W, CANVAS_H), (0, 0, 0, 0))
    od = ImageDraw.Draw(ov)
    for y in range(CANVAS_H // 2 - 200, CANVAS_H // 2 + 260):
        for x in range(CANVAS_W // 2 - 360, CANVAS_W // 2 + 360):
            dx = abs(x - CANVAS_W // 2) / 360
            dy = abs(y - CANVAS_H // 2) / 230
            dd = max(dx, dy)
            if dd < 1:
                ov.putpixel((x, y), (0, 0, 0, int(170 * (1 - dd) ** 0.5)))
    cv = cv.convert("RGBA")
    cv = Image.alpha_composite(cv, ov).convert("RGB")
    d = ImageDraw.Draw(cv)

    ft = load_font(110); fs = load_font(46); fd = load_font(38)
    if args.style == "gold":
        tc, sc1, sc2 = (255, 195, 50), (30, 22, 8), (30, 22, 8)
    else:
        tc, sc1, sc2 = (255, 255, 255), (20, 20, 25), (20, 20, 25)

    y = CANVAS_H // 2 - 110
    if args.title:
        b = d.textbbox((0, 0), args.title, font=ft)
        tx = (CANVAS_W - (b[2] - b[0])) // 2
        stroke(d, (tx, y), args.title, ft, tc, sc1, 8); y += 120
    if args.sub:
        b = d.textbbox((0, 0), args.sub, font=fs)
        sx = (CANVAS_W - (b[2] - b[0])) // 2
        stroke(d, (sx, y), args.sub, fs, (255, 255, 255), sc2, 5); y += 64
    if args.desc:
        b = d.textbbox((0, 0), args.desc, font=fd)
        dx2 = (CANVAS_W - (b[2] - b[0])) // 2
        stroke(d, (dx2, y), args.desc, fd, (255, 248, 220), sc2, 4)

    cv.save(args.out, quality=96)
    print("✅ 封面已生成:", args.out)

if __name__ == "__main__":
    main()
