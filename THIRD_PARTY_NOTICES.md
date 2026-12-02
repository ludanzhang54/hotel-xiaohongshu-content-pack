# Rights note / 权利说明

## Material / 素材

This folder contains a hotel Xiaohongshu content-pack skill imported from a hotel-AI workshop package retrieved on 2026-12-02. It includes a Chinese skill file, an English version, four Python scripts and supporting docs.

本文件夹包含一套酒店小红书图文技能，素材来自 2026-12-02 获取的酒店 AI 工作坊资料，含中文技能文件、英文版、四个 Python 脚本和配套文档。

## Licence status / 许可状态

**No licence file was supplied with the material.** This repository therefore does **not** grant an MIT licence over the imported content, even though other repositories in the same parent folder use MIT for their own work.

Check redistribution rights before making the repository public. Do not present the imported material as wholly original work. Keep this note in any copy or fork.

素材未附许可证文件。本仓库**不对导入内容授予 MIT 许可**，即使同一上级目录下的其他仓库对自己的作品使用 MIT。

公开发布前请确认分发权利，不要把它说成完全原创。任何复制或分支都保留本说明。

## Changes made in this repository / 本仓库的改动

1. `SKILL.md`: English version of the imported skill; the Chinese version is kept in full as `SKILL.zh-CN.md`. Both live in this one folder.
2. `scripts/*.py`: added Windows Chinese font paths (`C:/Windows/Fonts/msyh.ttc`, `C:/Windows/Fonts/simhei.ttf`) alongside the existing macOS/Linux paths, so cover text renders on Windows.
3. `scripts/save_pack.py`: added an optional `--root` argument. Default behaviour is unchanged (`~/Desktop/小红书`).
4. Added bilingual README, data/output format docs and invented sample payloads.

No ownership claim is made over the imported wording, examples or scripts beyond these adaptations.

除上述改动外，不对导入的原文、示例和脚本主张所有权。
