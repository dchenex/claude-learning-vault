---
tags: [keyboard, kyria, zmk]
updated: 2026-12-28
summary: My everyday split keyboard, with its firmware, hardware and the ideas behind the layout
source: https://github.com/dchenex/zmk-config
---
# Kyria: Overview

My everyday split keyboard. This note covers the board and the ideas behind the layout. The details are in:

- [[Kyria - Layers]]: what every key does
- [[Kyria - Combos]]: symbols, brackets and shortcuts typed by pressing two keys together

The version for my next keyboard is in [[Orca - Overview]]. General keyboard notes are in [[Keyboards - Overview]].

![[kyria-qwerty.png]]

## Firmware

The firmware is on GitHub: **[dchenex/zmk-config](https://github.com/dchenex/zmk-config)**

- [Keymap file](https://github.com/dchenex/zmk-config/blob/master/config/kyria_rev3.keymap): every layer, combo and macro
- [Builds](https://github.com/dchenex/zmk-config/actions): GitHub Actions builds one file for each half. Downloads expire (after 90 days by default), so run the build again if they're gone.

## The board

| | |
|---|---|
| Keyboard | Kyria rev3, split, 50 keys (25 per half) |
| Controllers | nice!nano v2 (wireless) |
| Knobs | Two rotary encoders, one per half |
| Firmware | ZMK |
| Keymap file | `config/kyria_rev3.keymap` in [dchenex/zmk-config](https://github.com/dchenex/zmk-config) |

Each half has 3 rows of 6 keys, 2 extra inner keys, and 5 thumb keys.

## How the layout works

The board has no number row, no F-row and no symbol keys. Everything is reached in one of four ways:

1. **Layers.** Holding a layer key changes what the other keys do. Num turns both halves into number pads, and Nav gives arrows and F-keys.
2. **Dual-use keys.** Tapping and holding do different things. The left thumb key is Space when tapped and Shift when held. It is the only Shift on the board.
3. **Combos.** Pressing two neighbouring keys together types a third thing. `Q` + `A` types `!`.
4. **Knobs.** Each knob changes job with the layer.

## The four layers

| # | Layer | How to reach it | What it is for |
|---|---|---|---|
| 0 | QWERTY | Always on | Normal typing |
| 1 | Gallium | Tap the Gallium key to switch on, tap again to switch off | An alternative letter arrangement |
| 2 | Num | Hold the left Num thumb key, or hold the right Space | Number pad on both halves |
| 3 | Nav | Hold the left pinky key (where Shift normally is), or the right Nav thumb key | Arrows, Home/End, F-keys |

Num and Nav each have a key on both halves, so one hand can hold the layer while the other types.

## Good to know

- The shortcuts are Windows ones: Win+L, Win+V, and Ctrl+Z/X/C/V.
- The number keys are number-pad codes, so on Windows they need NumLock on. NumLock is on the Num layer, on the Esc key.
- **Known bug:** `,` + `.` is assigned to both `}` and `<>`. Only one can work. See [[Kyria - Combos]].
