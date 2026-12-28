---
tags: [keyboard, orca, zmk]
updated: 2026-12-28
summary: Every two-key combo on my Orca layout
---
# Orca: Combos

Back to [[Orca - Overview]].

A combo is two keys pressed at the same moment. Each one only fires if nothing was typed in the last 250 ms, so fast typing doesn't set them off by accident. `U` + `O` waits 500 ms, because "ou" is so common in normal words.

All of these are on the same keys as on the Kyria. See [[Kyria - Combos]].

![[orca-combos.png]]

Each orange badge sits between the two keys that make it. `Sel` is H + K, `*…*` is H + J, `⊞V` is F + V, and `^⌫` is Bksp + '.

## Symbols: a key and the one below it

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

`I` + `O` could misfire on words with "io". If it does, give it the same 500 ms wait as `U` + `O`.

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

## Not on the Orca

There are no combos for Bluetooth, the bootloader, locking the PC or `<>`. See [[Orca - Changes from the Kyria]].
