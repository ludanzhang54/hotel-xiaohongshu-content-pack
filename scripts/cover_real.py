#!/usr/bin/env python3
# cover_real.py — 从 Wikimedia Commons 拉取真实照片 + 叠标题排版成小红书封面
# 用法: python3 cover_real.py "<搜索词>" <输出目录> [标题文字]
# 例:   python3 cover_real.py "Dujiangyan" ./covers "都江堰古城住这里"
# 依赖: pip install Pillow；需要系统中文字体(自动探测 PingFang/STHeiti)
import sys, os, json, textwrap, time, urllib.request, urllib.parse

UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) XHSHotelPack/1.0"

def http_get(url, timeout=30, retries=3):
    last = None
    for attempt in range(retries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            return urllib.request.urlopen(req, timeout=timeout).read()
        except urllib.error.HTTPError as e:
            last = e
            if e.code == 429 and attempt < retries - 1:
                time.sleep(2 * (attempt + 1))  # 限流退避
                continue
            raise
    raise last

def find_font():
    for p in [
        # Windows (added for cross-platform use)
        "C:/Windows/Fonts/msyh.ttc",
        "C:/Windows/Fonts/simhei.ttf",
        "/System/Library/Fonts/PingFang.ttc",
        "/System/Library/Fonts/STHeiti Medium.ttc",
        "/System/Library/Fonts/Supplemental/STHeiti Medium.ttc",
        "/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc",
    ]:
        if os.path.exists(p):
            return p
    return None

def search_commons(query, limit=5):
    api = "https://commons.wikimedia.org/w/api.php"
    params = {
        "action": "query", "format": "json", "generator": "search",
        "gsrsearch": query, "gsrnamespace": "6", "gsrlimit": str(limit),
        "prop": "imageinfo", "iiprop": "url|extmetadata", "iiurlwidth": "1080",
    }
    url = api + "?" + urllib.parse.urlencode(params)
    d = json.loads(http_get(url))
    out = []
    for pid, page in d.get("query", {}).get("pages", {}).items():
        ii = page.get("imageinfo", [{}])[0]
        em = ii.get("extmetadata", {})
        out.append({
            "url": ii.get("thumburl") or ii.get("url"),
            "author": em.get("Artist", {}).get("value", "未知"),
            "license": em.get("LicenseShortName", {}).get("value", "未知"),
            "page": "https://commons.wikimedia.org/wiki/File:" + page.get("title", "").replace("File:", ""),
        })
    return out

def wrap_text(draw, text, font, max_w):
    lines = []
    for para in text.split("\n"):
        line = ""
        for ch in para:
            if draw.textlength(line + ch, font=font) <= max_w:
                line += ch
            else:
                lines.append(line); line = ch
        lines.append(line)
    return lines

def make_cover(img_url, title, out_path, font_path):
    from PIL import Image, ImageDraw, ImageFont
    data = http_get(img_url)
    tmp = out_path + ".raw.jpg"
    with open(tmp, "wb") as f: f.write(data)
    im = Image.open(tmp).convert("RGB")
    W, H = 1080, 1440
    im = im.resize((W, H))
    # 底部渐变暗化便于放字
    overlay = Image.new("RGB", (W, H), (0, 0, 0))
    mask = Image.new("L", (W, H), 0)
    from PIL import ImageDraw as ID
    md = ID.Draw(mask)
    md.rectangle([0, H-560, W, H], fill=180)
    im = Image.composite(overlay, im, mask)
    d = ImageDraw.Draw(im)
    font = ImageFont.truetype(font_path, 64)
    lines = wrap_text(d, title, font, W-120)
    y = H - 560 + 40
    for ln in lines[-3:]:
        d.text((60, y), ln, font=font, fill=(255,255,255))
        y += 80
    im.save(out_path)
    os.remove(tmp)
    return out_path

def main():
    if len(sys.argv) < 3:
        print("用法: python3 cover_real.py <搜索词> <输出目录> [标题]")
        sys.exit(1)
    query, outdir = sys.argv[1], sys.argv[2]
    title = sys.argv[3] if len(sys.argv) > 3 else query
    os.makedirs(outdir, exist_ok=True)
    fp = find_font()
    if not fp:
        print("❌ 未找到中文字体，请安装字体或手动指定"); sys.exit(1)
    print("🔍 搜索 Wikimedia:", query)
    items = search_commons(query)
    if not items:
        print("❌ 未找到图片"); sys.exit(1)
    credit_lines = []
    for i, it in enumerate(items[:3]):
        op = os.path.join(outdir, f"real_cover{i+1}.png")
        make_cover(it["url"], title, op, fp)
        print(f"✅ {op}  (作者:{it['author'][:30]} {it['license']})")
        credit_lines.append(f"{os.path.basename(op)} 来源: {it['author']} @ Wikimedia Commons, {it['license']} — {it['page']}")
    # 写署名文件
    with open(os.path.join(outdir, "credits.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(credit_lines))
    print("\n📝 署名已写入 credits.txt，发布时须在正文末尾标注（is_original=false）")

if __name__ == "__main__":
    main()
