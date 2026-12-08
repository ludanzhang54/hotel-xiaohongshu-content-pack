# H07 小红书酒店图文生成器

**一个把酒店或民宿资料变成小红书图文包的技能：合规笔记 + 封面图 + 按酒店归档，最后由你手动复制发布。**

> ### 它不会替你发布
> 2026-07-12 实测：用脚本或定时任务调用 `xiaohongshu-mcp` 的 `publish_content` 会触发账号违规预警。本技能只写稿、做图、存档。最后一步——打开小红书 App 粘贴并点发布——永远由你完成。

## 它能做什么

- 输入酒店名 + 详情（位置、房型、亮点、价格、真实评价）。
- 出一篇面向客人的种草笔记：标题（≤20字）、正文（≤1000字）、6 个标签、违禁词自检。
- 做一张 1080×1440 封面：酒店实拍拼图、AI 图，或带署名的 Wikimedia 照片。
- 按 `桌面/小红书/<酒店名>/<M月D日号>/` 归档，同一家店多次写稿互不覆盖。
- 保留来源署名；房型、评分、评价不编造。

设计取舍：**只帮写，不帮发**。这是获客内容工具，不是收益管理分析工具。账号定位、选题和数据复盘用 `xiaohongshu-content-ops`。

## 快速开始

```bash
pip install -r requirements.txt
python3 -m py_compile scripts/*.py
python3 scripts/make_cover.py --folder examples/sample_photos \
  --out /tmp/xhs_work/cover.png --title "示例酒店" --sub "河畔店" \
  --desc "实拍拼图封面" --style gold
# 接着按 SKILL.zh-CN.md 第 2 步写笔记，第 4 步归档：
python3 scripts/save_pack.py --hotel "示例酒店" \
  --note examples/example_payload.zh-CN.md --images /tmp/xhs_work/cover.png --date 2026-07-13
```

示例照片目录没有随包提供——酒店照片是你自己的。把 `--folder` 指向任意含 4 张图的文件夹即可。

用自己的酒店时：让能写文件、能跑 Python 的 AI 按 `SKILL.zh-CN.md` 执行。输入字段见 `docs/DATA_FORMAT.zh-CN.md`，成品结构见 `docs/OUTPUT_FORMAT.zh-CN.md`。

## 目录结构

```
H07-hotel-xiaohongshu-content-pack/
├── SKILL.md                 # 英文版（主版本）
├── SKILL.zh-CN.md           # 中文版（原语言，完整保留）
├── README.md                # 英文说明
├── README.zh-CN.md          # 本文件
├── docs/
│   ├── DATA_FORMAT.md / DATA_FORMAT.zh-CN.md
│   └── OUTPUT_FORMAT.md / OUTPUT_FORMAT.zh-CN.md
├── examples/
│   ├── example_payload.md / example_payload.zh-CN.md
├── scripts/
│   ├── make_cover.py        # 实拍/AI 2×2 拼图 + 叠字
│   ├── cover_ai.py          # 单张 AI 底图叠标题
│   ├── cover_real.py        # Wikimedia 照片 + 标题 + 署名
│   └── save_pack.py         # 按酒店名和日期归档
├── requirements.txt
├── CONTRIBUTING.md
├── THIRD_PARTY_NOTICES.md
└── .gitignore
```

## 语言版本

英文版为主（`SKILL.md`），中文原版完整保留为 `SKILL.zh-CN.md`。安装到 AI 技能目录时**只装一个语言版本**；两个都装会出现两个名字不同、触发词重复的技能。

## GitHub 目录

GitHub 的仓库本身就是一个文件夹。这个仓库只有一个文件夹，中英文两个版本并排放在里面，不需要再建子文件夹或第二个仓库：

```
H07-hotel-xiaohongshu-content-pack/     <- 仓库
├── SKILL.md                            <- 英文版
├── SKILL.zh-CN.md                      <- 中文版
├── README.md / README.zh-CN.md
├── docs/ ... examples/ ... scripts/ ...
└── THIRD_PARTY_NOTICES.md
```

## 风险，说人话

- **平台规则**：自动发布、诱导互动可能让账号收到预警。只写稿，手动发。
- **证据**：缺信息它会追问，不会编房型、评分和评价。请给真实的酒店资料。
- **图片**：AI 图是示意，不是房间实物证明；Wikimedia 照片要在 `credits.txt` 和正文里署名。优先用酒店自己的照片。
- **账号安全**：不登录任何平台，不读隐私数据，不存密码。
- **许可状态**：公开发布前看 `THIRD_PARTY_NOTICES.md`。本仓库不对导入的原始内容授予许可证。

## 关于维护者

**Oriental Horizon Hospitality（东方地平线酒店管理）** 帮助酒店和经营者在中国、东南亚及更远的地方把生意做好。创始人有希尔顿、洲际、雅高、凯悦 13 年收益管理经验，曾任新加坡五星酒店收益总监。

**我们做什么**

- **咨询**：为单体酒店和品牌酒店做生意诊断、定价和渠道
- **陪跑**：和老板、团队一起做，直到改动真正见效
- **培训**：面向酒店业所有人（老板、酒店团队、学生）的实用培训，包括怎么在日常工作里用 AI
- **开源**：给酒店用的免费 AI skill，任何人都可以用、可以改

**经营成绩**：我们的公司接手过一家三线城市的四星酒店，一年亏损约 180 万元，次年盈利约 200 万元。创始人还经营过一家海边民宿，连续五年是当地市场第一。

**免费咨询：告诉我们你的情况，我们会如实告诉你能不能帮上忙。**

- LinkedIn: https://www.linkedin.com/in/ludan-zhang54/
- X: https://x.com/HotelAI_Ludan
- 公司网站: https://orientalhorizon.com.cn
- GitHub: https://github.com/ludanzhang54
- 微信: Oriental_Horizon
- WhatsApp: +65 86796635
- 邮箱: ludanzhang54@gmail.com
- 播客：到各平台搜索《张小姐看酒店生意》

## 署名与许可

本包改编自公开可下载的酒店 AI 工作坊资料包（2026-12-02 获取），原文、示例和脚本归原作者。改动见 `THIRD_PARTY_NOTICES.md`。

上面作者介绍里的“开源”指作者的其他仓库（使用 MIT 许可）。本仓库自身不带许可文件。
