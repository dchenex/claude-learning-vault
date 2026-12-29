---
tags: [keyboard, layout, frozen]
updated: 2026-12-29
summary: QWERTY's drawbacks, and how Dvorak, Colemak, Colemak-DH and Workman differ
---
# Keyboards: Alpha Layouts

Back to [[Keyboards - Overview]].

| Layout | Made by | Keys changed from QWERTY | Main idea |
|---|---|---|---|
| Dvorak | August Dvorak, 1936 | 31 | Vowels on the left, consonants on the right |
| Colemak | Shai Coleman, 2006 | 17 | Keeps QWERTY shortcuts, 74% of typing on the home row |
| Colemak-DH | Colemak offshoot | | Moves D and H out of the center column |
| Workman | OJ Bucao, 2010 | 21 | Less finger travel, fewer center-column reaches |

## Drawbacks of QWERTY

- Common letter pairs use the same finger ("ed"), one hand, or a jump over the home row.
- Most typing falls on the left hand, which is the weaker one for most people.
- Only 32% of typing is on the home row, with 52% on the top row and 16% on the bottom.

How often each key is used (darker means more):

![[heatmap-qwerty.png]]

## Dvorak

![[alpha-dvorak.png|700]]

- 70% of typing is on the home row, 22% on the top row and 8% on the bottom.
- The right hand does more of the work, and common letter pairs avoid adjacent fingers.
- The original number row ran 7 5 3 1 9 0 2 4 6 8. Programmer Dvorak still uses that order:

![[alpha-programmer-dvorak.png|700]]

## Colemak

![[alpha-colemak.png|700]]

- Keeps most of the non-letter keys (only `;` and Caps Lock change) and most common shortcuts.
- Splits common pairs between hands. For "ed", QWERTY uses the left middle finger twice, while Colemak uses the right middle finger, then the left index.
- Caps Lock becomes a second Backspace.
- The name combines Coleman and Dvorak.

The same heatmap, with more of the dark keys on the home row:

![[heatmap-colemak.png]]

## Colemak-DH

![[alpha-colemak-dh.png]]

- D and H move to more comfortable positions.
- G goes back to its QWERTY position.
- V moves one key to the right, so Ctrl+V moves too.
- The center column is used less.
- For Vim on this layout, see [[Vim Commands]].

## Workman

![[alpha-workman.png|700]]

- Built on the idea that each finger has preferred movements. The index finger would rather curl in than stretch sideways.
- Gives the two center columns low priority, like Colemak-DH.
- Trade-off: more same-finger letter pairs.

## Sources

- [Colemak](https://en.wikipedia.org/wiki/Colemak), Wikipedia
- [Alternative keyboard layouts](https://deskthority.net/wiki/Alternative_keyboard_layouts), Deskthority
- [Colemak-DH](https://colemakmods.github.io/mod-dh/)
- [Workman](https://workmanlayout.org/)
