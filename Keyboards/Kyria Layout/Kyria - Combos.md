---
tags: [keyboard, kyria, zmk, frozen]
updated: 2026-12-29
summary: Every key combo on my Kyria layout
---
# Kyria: Combos

Back to [[Kyria - Overview]].

A combo is two or more keys pressed at the same moment. Each one only fires if nothing was typed in the last 250 ms, so fast typing doesn't set them off by accident. Key names below are the QWERTY ones. For Gallium, use the same positions: see [[Kyria - Layers]].

![[kyria-combos.png]]

Each orange badge sits between the two keys that make it. `()`, `[]` and `{}` skip a key: U + O, J + L and M + `.`. `Sel` is H + K, `*…*` is H + J, `⊞V` is F + V, and `^⌫` is Bksp + '. The system combos at the bottom of this note aren't shown.

## Symbols: a key and the one below it

The left hand and the start of the right follow the usual Shift+number order, left to right.

| Keys | Types | | Keys | Types |
|---|---|---|---|---|
| Esc + Tab | `` ` `` | | Y + H | `^` |
| Q + A | `!` | | U + J | `&` |
| W + S | `@` | | I + K | `*` |
| E + D | `#` | | O + L | `_` |
| R + F | `$` | | P + ; | `-` |
| T + G | `%` | | Bksp + ' | Ctrl+Backspace (delete a word) |

## Brackets: right hand, side by side

Each row of the keyboard has its own bracket type. The left pair opens, the right pair closes, and the outer two keys type both and put the cursor inside.

| Row | Open | Close | Both, cursor inside |
|---|---|---|---|
| Top | U + I = `(` | I + O = `)` | U + O = `()` |
| Middle | J + K = `[` | K + L = `]` | J + L = `[]` |
| Bottom | M + , = `{` | , + . = `}` | M + . = `{}` |

> [!bug] `,` + `.` is assigned twice
> The keymap gives this pair both `}` and `<>` (with the cursor inside). Only one can work. On the Orca it is just `}`. See [[Orca - Combos]].

## Editing: mostly the left bottom row

| Keys | Does |
|---|---|
| Z + X | Undo (Ctrl+Z) |
| X + C | Cut (Ctrl+X) |
| C + V | Copy (Ctrl+C) |
| V + B | Paste (Ctrl+V) |
| F + V | Clipboard history (Win+V) |
| H + K | Select from the start to the end of the line |
| H + J | Put a `*` at the start and end of the line |

## System: thumb and inner keys

| Keys | Does |
|---|---|
| PrtSc + Play | Lock the PC (Win+L) |
| Del + left Space | Bluetooth device 1 (profile 0) |
| Left Enter + Num | Bluetooth device 2 (profile 1) |
| Caps + right Nav | Forget the current Bluetooth pairing |
| Gallium + right Space | Forget **all** Bluetooth pairings |
| Left Alt + Ctrl + Space | Bootloader, for flashing the left half |
| Right Space + Ctrl + Win | Bootloader, for flashing the right half |

The combo that forgets the current pairing is named `BT2` in the keymap file, but it doesn't select a third device.
