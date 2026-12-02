# Output format

## The note (`笔记.md`)

```
标题：<title>

正文：
<body>

标签：<tag1> <tag2> <tag3> <tag4> <tag5> <tag6>

合规自检：- [ ] absolute claims ...
```

- Title <= 20 characters. Body <= 1000 characters (400-600 preferred).
- First three lines carry the SEO long-tail keywords.
- Structure: hook -> location -> room experience -> pros / cons -> who it suits -> comment prompt.
- Six tags. No "like and follow" ending.

## The cover files

- `封面1.png` is the main cover; `封面2.png` and later are supporting images.
- 1080x1440, 2x2 collage, dark centre overlay, bold outlined title.
- `credits.txt` exists only when Wikimedia photos were used; it lists author, licence and source page.

## Folder structure

```
Desktop/Xiaohongshu/<property>/<Mmonth Dday>/
├── 笔记.md
├── 封面1.png
├── 封面2.png
└── credits.txt          # only when external photos were used
```

`--root` changes the Desktop root. Existing files in the same folder are never overwritten.

## Handoff

The assistant states the folder path and that the user must publish manually in the Xiaohongshu app. No API call, no scheduled publishing, no credential use.
