# Storyboard Spec

## Full Markdown Plan

Use Chinese by default. Include:

```markdown
# 《角色名》Cos 摄影策划案

## 前提与假设
## 1. 角色信息
## 2. 角色心路历程 / 剧情解读 / 性格分析
### 2.1 核心人物命题
### 2.2 心路历程分段
### 2.3 性格与视觉表达
### 2.4 拍摄叙事线
## 3. 拍摄建议
| # | 对应心路/剧情阶段 | 画面主题 | 景别/取景 | 模特动作 | 背景与构图 | 焦段/机位 | 打光 | 道具与注意事项 |
## 4. 道具参考与准备清单
## 5. 拍摄顺序建议
## 6. 现场执行清单
```

The recommendation table must have one valid Markdown row per shot.

## One-Page Markdown

Use this compact table:

```markdown
# 《角色 x 概念》一图流脚本参考

## 基础设定
- 角色：
- 地点：
- 氛围：
- 镜头：
- 机位：
- 禁区/安全：

## 一图流脚本
| 段落 | 镜头 | 画面目标 | 景别 | 模特动作 | 机位运动 | 关键道具/光 |

## 现场速记
```

Default sectioning for 20 shots:

- A: 01-05, entry and setup.
- B: 06-10, music/trigger/action change.
- C: 11-15, relationship/space/turning point.
- D: 16-20, emotional payoff and exit.

## HTML One-Pager

Use `assets/onepager-template.html` as the baseline. Preserve:

- dark poster style
- 5 meta cards
- 4 vertical stage columns
- 5 shot cards per stage for 20 shots
- bottom blocks for video actions, props, and shooting mantra

Keep card text short:

- `景别`: 8-16 Chinese characters when possible.
- `动作`: one executable action phrase.
- `机位`: focal length + simple movement.
- `重点`: light, prop, or emotional cue.

## Continuity Checklist

Before final export, check each adjacent pair:

1. Posture continuity: standing, sitting, crouching, rising, walking.
2. Prop continuity: where the main prop is and who holds it.
3. Location continuity: wall, box, alley center, exit light.
4. Movement continuity: stillness -> small motion -> larger motion -> stillness.
5. Emotional continuity: avoid sudden mood jumps without a transition shot.

Write transition language directly into shot actions, such as:

- `继续坐在货箱旁`
- `坐姿不变`
- `从货箱旁慢慢起身`
- `站稳后`
- `维持站姿`

## Camera Movement Vocabulary

Prefer simple operations:

- 固定机位
- 从后向前缓慢推进
- 从前方轻微后退跟拍
- 从左向右水平横移一小步
- 后方慢跟三步
- 低机位向前缓推

Avoid complex orbiting, fast gimbal moves, crane moves, or multi-axis moves unless requested.
