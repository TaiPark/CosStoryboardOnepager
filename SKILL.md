---
name: cos-storyboard-onepager
description: Generate Chinese Cos/Cosplay photography storyboard deliverables from a rough shoot idea. Use when the user asks for Cos shoot planning, character/location/music-driven storyboard scripts, camera/action shot lists, one-page 一图流 references, or Markdown + HTML + PNG outputs for Cos photography execution.
---

# Cos Storyboard Onepager

## Overview

Turn a rough Cos/Cosplay shoot idea into a production-ready package:

1. A complete Chinese Markdown shoot plan.
2. A condensed one-page Markdown reference.
3. A one-page HTML poster.
4. A PNG rendered from that HTML.

Use this for Cos/Cosplay photography, not generic film storyboards. If the request is only for a text brainstorm, provide the text plan first and offer files only if useful.

## Workflow

1. Extract inputs: character, source work, outfit/version, location, music, mood/reference work, action difficulty, shot count, props, lenses, lighting, safety constraints, and output language.
2. Ask only for blocking ambiguity such as an unclear character/source or a required location constraint. Otherwise choose defaults and state assumptions.
3. Build a short story arc before shot rows. Include emotional stages and how the model moves through the space.
4. Draft the full Markdown shoot plan using the structure in `references/storyboard-spec.md`.
5. Run a continuity pass before writing final files:
   - Adjacent shots must preserve or explicitly transition posture: standing, crouching, sitting, rising, walking.
   - Prop state must carry forward: guitar bag on back, beside leg, held in front, set down, picked up.
   - Location must carry forward or transition: main path, corner, wall, box area, center of alley, exit light.
   - Movement intensity must be consistent with the requested difficulty.
6. Create the one-page reference:
   - Default to 4 sections of 5 shots when producing 20 shots.
   - Each card must include `景别`, `动作`, `机位`, and `重点`.
   - Keep wording compact enough to fit a 1440 x 1920 poster.
7. Render PNG from HTML using `scripts/render_html_to_png.py` after every HTML change.
8. Verify outputs exist, shot count is correct, continuity language is present, and PNG dimensions are reported.

## Outputs

Use the local current date and sanitized role name:

```text
YYYYMMDD_角色名_Cos摄影策划案.md
YYYYMMDD_角色名_一图流脚本参考.md
YYYYMMDD_角色名_一图流脚本参考.html
YYYYMMDD_角色名_一图流脚本参考.png
```

Write to `outputs/` when that directory exists in the current workspace. Otherwise write to the current directory.

If a filename exists, append `_v2`, `_v3`, etc.

## Required Shot Fields

Every full-plan shot must include:

- `#`
- emotional/story stage
- shot theme
- `景别/取景`
- model action
- background/composition
- focal length/camera movement
- lighting
- prop/safety notes

Every one-page shot card must include:

- number and short title
- `景别`
- `动作`
- `机位`
- `重点`

Default to 20 shots unless the user requests another count.

## Continuity Rules

Make the shoot executable as one continuous sequence, not disconnected poses. Prefer chains like:

```text
进入场地 -> 贴墙停住 -> 缩下身体 -> 坐下 -> 坐姿小动作 -> 起身 -> 站姿动作 -> 被看见僵住 -> 继续站姿/走位 -> 背影收尾
```

Avoid unexplained jumps such as:

- sitting in one shot then dancing in the next without rising
- holding a prop in one shot then having it disappear
- being at the wall then suddenly centered in the alley without a transition
- switching from low-action to complex dance without user approval

## Resources

- Read `references/storyboard-spec.md` for the output schema, continuity checklist, and one-page layout requirements.
- Use `assets/onepager-template.html` as the visual baseline for one-page HTML.
- Use `scripts/render_html_to_png.py` to export the HTML to PNG.

## Rendering Command

```bash
python3 /Users/bili/.codex/skills/cos-storyboard-onepager/scripts/render_html_to_png.py \
  outputs/YYYYMMDD_角色名_一图流脚本参考.html \
  outputs/YYYYMMDD_角色名_一图流脚本参考.png \
  --width 1440 --height 1920
```

If rendering fails because Chrome/Chromium is unavailable, still deliver Markdown and HTML, then tell the user exactly what renderer is missing.
