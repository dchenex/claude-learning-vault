---
tags: [keyboard, orca, zmk]
updated: 2026-12-28
summary: My Kyria layout moved to the Keychron Orca Echo, with firmware status and board details
source: https://github.com/dchenex/zmk-config-orca
---
# Keychron Orca Echo: Overview

My Kyria layout, moved to the Keychron Orca Echo. The details are in:

- [[Orca - Layers]]: what every key does
- [[Orca - Combos]]: symbols, brackets and shortcuts
- [[Orca - Changes from the Kyria]]: what moved, what's new and what's gone

The original is in [[Kyria - Overview]]. General keyboard notes are in [[Keyboards - Overview]]. There is also an [interactive layout page](https://dchenex.github.io/zmk-config-orca/).

> [!info] Status
> The keymap is written but hasn't been built or tested on a real board. When last checked (13 December 2026), Keychron hadn't published the ZMK board files it needs, and shipping was estimated for March to April 2027.

![[orca-qwerty.png]]

The board as sold, with its stock keycaps:

![[orca-photo.png]]

## Firmware

The firmware is on GitHub: **[dchenex/zmk-config-orca](https://github.com/dchenex/zmk-config-orca)**

- [Keymap file](https://github.com/dchenex/zmk-config-orca/blob/main/config/orca_echo.keymap): every layer, combo and macro
- There is no build to download yet, because it needs Keychron's board files.

## The board

| | |
|---|---|
| Keyboard | Keychron Orca Echo, split, low profile, 49 keys (25 left, 24 right) |
| Pointing | Trackball under the right thumb |
| Scrolling | A touch scroll pad on each half |
| Wheel | One thumb wheel, on the left half |
| Firmware | ZMK |
| Connections | USB-C, 2.4 GHz dongle, Bluetooth (3 devices) |
| Keymap file | `config/orca_echo.keymap` in [dchenex/zmk-config-orca](https://github.com/dchenex/zmk-config-orca) |

Each half has the same 3 rows of 6 keys as the Kyria, plus 1 inner key and a bottom row that ends at the thumb.

## How the layout works

The ideas are the same as on the Kyria: layers, keys that do one thing when tapped and another when held, and combos. The trackball adds a mouse layer that switches itself on.

| # | Layer | How to reach it | What it is for |
|---|---|---|---|
| 0 | QWERTY | Always on | Normal typing |
| 1 | Num | Hold either bottom corner key | Number pad on both halves |
| 2 | Nav | Hold either inner key (next to `B` or `N`) | Arrows, page keys, media, F-keys |
| 3 | Mouse | Move the trackball | Mouse clicks, back and forward |

Num and Nav are mirrored, so either hand can hold the layer while the other types.

## Before it can be used

1. Check the key positions in the keymap against Keychron's board files.
2. Connect the trackball to the Mouse layer in the board settings.
3. Limit Bluetooth to 3 devices, so the switch key cycles only through the ones the Orca has.
4. Add the build files, then build the firmware with GitHub Actions.
5. Set how many steps the thumb wheel sends per turn.
