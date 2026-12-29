---
tags: [vim, shortcuts, frozen]
updated: 2026-12-29
summary: Cheat sheet of Vim commands
---
# Vim Commands

## Basics

| Command | Action | Capital |
|:-:|---|---|
| i / I | Insert | Insert at start of line |
| a / A | Append | Append at end of line |
| o / O | New line below | New line above |
| r / R | Replace one character | Replace mode |
| u / U | Undo | Restore line |
| ctrl + r | Redo | |
| x | Delete character | |
| s | Delete character and insert | |
| J | Join lines | |
| . | Repeat last change | |
| Esc | Leave insert mode | |
| :w | Save | |
| :q / :q! | Quit / quit without saving | |
| :wq or ZZ | Save and quit | |

## Edit and copy

| Command | Action |
|:-:|---|
| c / cc | Change / change line |
| d / dd | Delete / delete line |
| y / yy | Yank / yank line |
| p / P | Put after / before |
| gu / gU | Lower case / UPPER CASE |
| ~ | Switch case |
| ctrl + a / ctrl + x | Increase / decrease number |
| "+p | Paste from clipboard (ctrl + shift + v does it in many terminals) |

`c`, `d`, `y`, `gu` and `gU` wait for a [movement](#Movement) or a [selection](#Selecting): `dw` deletes to the next word, `d$` to the end of the line, `yG` copies to the end of the file.

## Movement

| Command | Action |
|:-:|---|
| h j k l | Left, down, up, right |
| w / b / e | Next word / back a word / end of word (capitals use WORDs) |
| 0 / ^ / $ | Start of line / first non-blank / end of line |
| f / F | Find character forwards / backwards |
| t / T | Until character forwards / backwards |
| ; / , | Repeat last f or t forwards / backwards |
| gg / G | First line / last line |
| :# | Go to line number |
| H / M / L | Top / middle / bottom of screen |

## Search and replace

| Command | Action |
|:-:|---|
| / or ? | Search forwards / backwards |
| n / N | Next / previous match |
| * or # | Next / previous use of the current word |
| :%s/old/new/g | Replace in the whole file |
| :%s/old/new/gc | Same, with confirmation |
| :noh | Clear search highlight |

## Selecting

| Command | Action |
|:-:|---|
| v / V / ctrl + v | Visual / line / block mode |
| a / i | Around / inside, followed by one of: |
| w / s / p | Word / sentence / paragraph |
| b / t | Bracket block / tag |

Example: `ciw` changes the word under the cursor.

## Colemak-DH version

The commands keep their letters, so the keys move with the layout and `h` `j` `k` `l` no longer sit side by side. The layout is described in [[Keyboards - Alpha Layouts]]. This sheet uses an older version, with K and M swapped.

![[vim-colemak-dh.png]]

## Sources

- [Udemy Vim cheat sheet](https://www.udemy.com/course/vim-commands-cheat-sheet/learn/lecture/6593360?start=1#overview)
