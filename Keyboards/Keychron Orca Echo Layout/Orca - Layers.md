---
tags: [keyboard, orca, zmk, frozen]
updated: 2026-12-29
summary: What every key does on each layer of my Orca layout
---
# Orca: Layers

Back to [[Orca - Overview]]. In the diagrams, `·` means the key does the same as on the layer below.

In the graphics, blue keys are the ones that reach the layer, dark keys do the same as on the layer below, and small text is what a key does when held.

## Layer 0: QWERTY

![[orca-qwerty.png]]

```
LEFT HALF                                 RIGHT HALF
Esc  Q      W    E    R     T                    Y      U    I    O        P  Bksp
Tab  A      S    D    F     G                    H      J    K    L        ;  '
Del  Z      X    C    V     B   Nav       Nav    N      M    ,    .        /  Enter
Num  PrtSc  Win  Alt  Ctrl  Space        (ball)  Space  Alt  Win  BT/Caps  Num
```

### Keys that do more than one thing

| Key | Tap | Hold | Other |
|---|---|---|---|
| Left Space | Space | Shift | The only Shift key |
| Right Space | Space | Ctrl | |
| `/` | `/` | `\` | |
| PrtSc | Print Screen | Ctrl+Print Screen (0.4 seconds) | |
| BT/Caps | Next Bluetooth device | Caps Lock (0.5 seconds) | |
| Del | Delete | | With Shift: Backspace |
| Nav (both inner keys) | | Nav layer | |
| Num (both bottom corners) | | Num layer | |

## Layer 1: Num

![[orca-num.png]]

Hold either bottom corner key.

```
NumLk  /  7  8  9  -                    /  7  8  9  -  ·
=      *  4  5  6  +                    *  4  5  6  +  =
·      0  1  2  3  .  Bksp         ·    0  1  2  3  .  ·
·      ·  ·  ·  ·  ·                    ·  ·  ·  ·  ·
```

- Both halves have the same number pad. Hold Num with one hand and type numbers with the other.
- `=` is on Tab on the left and on `'` on the right.
- The left Nav key becomes Backspace.
- The number keys are number-pad codes, so on Windows they need NumLock on.

## Layer 2: Nav

![[orca-nav.png]]

Hold either inner key.

```
·  ·    F7  F8  F9  ·                   PgUp  ·     PgDn   Prev  Play  Next
·  ·    F4  F5  F6  ·                   Home  Up    End    ·     ·     ·
·  F10  F1  F2  F3  ·  ·           ·    Left  Down  Right  ·     ·     ·
·  ·    ·   ·   ·   ·                   ·     ·     ·      ·     ·
```

- The arrows are an upside-down T: Up is on `J`, with Left, Down and Right on `N`, `M` and `,`.
- Home and End are on either side of Up, with Page Up and Page Down directly above them.
- Previous track, Play/Pause and Next track are on `O`, `P` and Backspace.
- Hold F1 for F11, and hold F2 for F12.

## Layer 3: Mouse

![[orca-mouse.png]]

Meant to switch on when the trackball moves and off again shortly after it stops. This needs a setting in Keychron's board files, so it isn't connected yet.

| Key | Does |
|---|---|
| H | Back |
| J | Left click |
| K | Middle click |
| L | Right click |
| ; | Forward |

Every other key works as normal. This layer is the only place in the keymap with mouse buttons.

## Thumb wheel

| Layer | Wheel |
|---|---|
| QWERTY | Volume |
| Num | Fast forward / rewind |
| Nav | Screen brightness |
