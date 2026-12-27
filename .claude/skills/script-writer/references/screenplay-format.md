# Screenplay Format (Markdown-friendly)

A plain-text adaptation of the industry screenplay format that reads well in Markdown, chat and AI tools.

## Episode header

```
EP03 · "You Fired the Wrong Intern"
```

## Scene heading

Number every scene within the episode. Always `INT.` or `EXT.`, a location name that matches the bible, and a time of day.

```
2. INT. MERIDIAN GROUP — BOARDROOM — DAY
```

Allowed times: `DAY`, `NIGHT`, `DAWN`, `DUSK`, `CONTINUOUS`, `LATER`, `MOMENTS LATER`.

## Action lines

Present tense, short paragraphs (max 3 lines). Introduce a character in CAPS the first time they appear in the series, with age and one visual detail.

```
The door bangs open. QIN MO (22, cheap hoodie, staff badge on a shoelace) walks in carrying coffee.
```

## Dialogue

Character name in CAPS, indented. Parentheticals only when the delivery is not obvious.

```
                    DIRECTOR HUANG
          (not looking up)
          You're fired. Leave the coffee.
```

## Other elements

- `V.O.` voice-over, `O.S.` off-screen: `QIN MO (V.O.)`
- `INSERT —` a close-up of an object: `INSERT — the badge: "Chairman's Office".`
- `FLASHBACK —` / `END FLASHBACK`
- `SFX:` an important sound: `SFX: a phone buzzes, again and again.`
- `CUT TO:` only for a deliberate hard cut; otherwise omit transitions.

## Chinese scripts (中文剧本)

The same structure works in Chinese. Use:

```
第3集 ·《你开除错了实习生》

2. 内景 · 美瑞集团会议室 · 日

门被撞开。秦默（22岁，廉价卫衣，工牌挂在鞋带上）端着咖啡走进来。

黄总监：（头也不抬）你被开除了。咖啡留下。
```

`内景 / 外景`, `日 / 夜 / 黄昏 / 清晨`, and `角色名：（表演提示）台词`.
