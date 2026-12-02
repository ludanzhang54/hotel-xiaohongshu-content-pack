#!/usr/bin/env python3
# save_pack.py — 把小红书酒店图文归档到 桌面/小红书/<酒店名>/[<M月D日号>/]
# 用法:
#   python3 save_pack.py --hotel "酒店名" --note note.md \
#       --images a.png b.png [--credit credits.txt] [--extra x.json] [--date 2026-07-13]
# 说明:
#   - 自动建 桌面/小红书/<酒店名>/ （文件名做安全净化）
#   - 传 --date（或默认今天）则进一步建 桌面/小红书/<酒店名>/<M月D日号>/ 子文件夹
#     例如 --date 2026-07-13 → 7月13号/，避免同一酒店多篇文章互相覆盖
#   - 同名酒店/同名日期已存在则直接归入，不覆盖已有文件
#   - 笔记写成 笔记.md；图片写成 封面1.png / 封面2.png ...；署名写成 credits.txt
import sys, os, shutil, argparse, datetime

XHS_DIR = os.path.expanduser("~/Desktop/小红书")
BAD = '/\\:*?"<>|\t\n\r'

def sanitize(name):
    s = "".join(c for c in name if c not in BAD).strip()
    return s or "未命名酒店"

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--hotel", required=True, help="酒店名称，用作文件夹名")
    ap.add_argument("--note", required=True, help="笔记 md 路径（若存在）或笔记正文文本")
    ap.add_argument("--images", nargs="*", default=[], help="封面图片路径列表")
    ap.add_argument("--credit", default=None, help="署名文件 credits.txt 路径")
    ap.add_argument("--extra", nargs="*", default=[], help="额外要归档的文件（如 payload.json）")
    ap.add_argument("--date", default=None, help="日期子文件夹，格式 YYYY-MM-DD；默认今天。存到 <酒店名>/<M月D日号>/")
    ap.add_argument("--root", default=None, help="输出根目录；默认 ~/Desktop/小红书。英文环境可传 ~/Desktop/Xiaohongshu")
    args = ap.parse_args()

    root = os.path.expanduser(args.root) if args.root else XHS_DIR
    base = os.path.join(root, sanitize(args.hotel))
    # 日期子文件夹（如 7月13号），无 --date 时退化为旧行为（直接存酒店根目录）
    if args.date:
        try:
            dy = datetime.date.fromisoformat(args.date)
            datename = f"{dy.month}月{dy.day}号"
        except Exception:
            dy = datetime.date.today()
            datename = f"{dy.month}月{dy.day}号"
        base = os.path.join(base, datename)
    os.makedirs(base, exist_ok=True)
    created = not os.path.exists(os.path.join(base, "笔记.md"))

    # 笔记
    if os.path.exists(args.note):
        shutil.copy2(args.note, os.path.join(base, "笔记.md"))
    else:
        with open(os.path.join(base, "笔记.md"), "w", encoding="utf-8") as f:
            f.write(args.note)

    # 图片
    for i, img in enumerate(args.images, 1):
        if os.path.exists(img):
            ext = os.path.splitext(img)[1] or ".png"
            shutil.copy2(img, os.path.join(base, f"封面{i}{ext}"))

    # 署名
    if args.credit and os.path.exists(args.credit):
        shutil.copy2(args.credit, os.path.join(base, "credits.txt"))

    # 额外文件
    for ex in args.extra:
        if os.path.exists(ex):
            shutil.copy2(ex, os.path.join(base, os.path.basename(ex)))

    print(f"✅ 已保存到: {base}")
    print(f"   酒店文件夹: {os.path.basename(base)}  ({'新建' if created else '已存在，自动归入'})")
    for f in sorted(os.listdir(base)):
        print("   -", f)

if __name__ == "__main__":
    main()
