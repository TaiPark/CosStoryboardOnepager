# Cos Storyboard Onepager / Cos 分镜一图流

Reusable Codex skill for turning a rough Cos/Cosplay shoot idea into a production-ready storyboard package:

一个可复用的 Codex Skill，用于把 Cos/Cosplay 拍摄想法整理成可执行的分镜脚本成品：

- full Chinese Markdown shoot plan / 完整中文 Cos 摄影策划案
- compact one-page Markdown reference / 压缩版一图流 Markdown
- poster-style HTML onepager / 海报式一图流 HTML
- PNG exported from the HTML / 从 HTML 导出的 PNG 图片

## What It Does / 功能

This skill is designed for Cos/Cosplay photography planning, especially when an idea includes a character, location, music, reference mood, props, lens choices, or movement constraints.

这个 Skill 专门服务 Cos/Cosplay 摄影策划，适合输入角色、地点、音乐、参考氛围、道具、镜头选择、动作难度等信息。

It emphasizes:

它会重点保证：

- a clear story arc before shot rows / 分镜前先建立清晰叙事线
- executable model actions / 模特动作可直接执行
- simple camera movement / 机位运动简单可拍
- continuity between adjacent shots / 相邻镜头动作连续
- one-page visual reference for on-site shooting / 现场可快速扫读的一图流参考

## Installation / 安装

Clone or copy this repository into your Codex skills directory:

将本仓库克隆或复制到 Codex skills 目录：

```bash
mkdir -p ~/.codex/skills
git clone git@github.com:TaiPark/CosStoryboardOnepager.git ~/.codex/skills/cos-storyboard-onepager
```

If your Codex home is customized, place it under:

如果你的 Codex home 路径不同，请放到：

```text
$CODEX_HOME/skills/cos-storyboard-onepager
```

## Usage / 使用

Invoke the skill explicitly:

显式调用：

```text
$cos-storyboard-onepager
```

Example prompt:

示例输入：

```text
Use $cos-storyboard-onepager to create a Cos shoot plan.
Character: 后藤独 from 孤独摇滚
Location: 上海中成智谷
Music: NIGHT DANCER chorus
Mood reference: 在超市后门吸烟的二人
Movement: simple, small hand-and-foot gestures
Output: Markdown + HTML + PNG
```

## Outputs / 输出文件

By default, the skill writes to `outputs/` when that directory exists, otherwise to the current directory.

默认输出到当前项目的 `outputs/` 目录；如果不存在，则输出到当前目录。

```text
YYYYMMDD_角色名_Cos摄影策划案.md
YYYYMMDD_角色名_一图流脚本参考.md
YYYYMMDD_角色名_一图流脚本参考.html
YYYYMMDD_角色名_一图流脚本参考.png
```

## Continuity Rule / 连贯性规则

The skill requires a continuity pass before final export. Adjacent shots should preserve or explicitly transition:

最终导出前必须做动作连贯性检查。相邻镜头需要保持或明确过渡：

- posture / 姿态：站、坐、蹲、起身、行走
- prop state / 道具状态：背着、抱着、放下、拿起
- location / 空间位置：主路、转角、墙边、货箱、巷道中央、出口光
- movement intensity / 动作强度：静止、小动作、走位、收束

Example continuity chain:

示例动作链：

```text
进入场地 -> 贴墙停住 -> 缩下身体 -> 坐下 -> 坐姿小动作 -> 起身 -> 站姿动作 -> 被看见僵住 -> 继续站姿/走位 -> 背影收尾
```

## PNG Rendering / PNG 导出

The bundled script renders the HTML onepager to PNG using Chrome or Chromium headless.

内置脚本会使用 Chrome/Chromium 无界面模式把 HTML 一图流导出为 PNG。

```bash
python3 scripts/render_html_to_png.py \
  outputs/YYYYMMDD_角色名_一图流脚本参考.html \
  outputs/YYYYMMDD_角色名_一图流脚本参考.png \
  --width 1440 --height 1920
```

The script checks common Chrome/Chromium locations and prints an actionable error if no renderer is available.

脚本会自动查找常见 Chrome/Chromium 路径；如果没有可用渲染器，会输出明确错误信息。

## Repository Layout / 仓库结构

```text
cos-storyboard-onepager/
├── SKILL.md
├── agents/
│   └── openai.yaml
├── assets/
│   └── onepager-template.html
├── references/
│   └── storyboard-spec.md
└── scripts/
    └── render_html_to_png.py
```

## Notes / 备注

This skill is scoped to Cos/Cosplay photography planning, not generic film scripting.

本 Skill 聚焦 Cos/Cosplay 摄影策划，不是通用影视剧本工具。
