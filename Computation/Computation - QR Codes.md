---
tags: [explained, computing, logic]
updated: 2026-12-31
summary: The five parts of a QR code, how it repairs damage, what the 30% means, and the types of QR code
written_by: ai
---
# Computation - QR Codes

## QR code anatomy

![[card-qr-anatomy.png|700]]

A grid of dots, dark for 1 and light for 0, holding a message plus repair data.

| Part | Where | What it does |
|---|---|---|
| Finder | Big squares in three corners | Shows where the code is. The corner without one shows which way is up. |
| Timing | Dashed lines between the finders | Alternate dark and light, so the scanner can count rows and columns |
| Format | Strips next to the finders | Gives the repair level and the mask |
| Data | The rest | Holds the message and repair data |
| Alignment | Small square near the fourth corner | Corrects for tilt and curved surfaces |

**The mask** flips some data dots, to avoid blank areas and fake finders. The scanner flips them back.

**How repair works.** The message sets points on a line, and extra points on the same line are sent with it. If one arrives wrong, the others still line up, so you know which it is and what it should be.

![[qr-error-repair.png|480]]

Each error takes two extra points. With one extra, you would see that something is wrong, but not which point. QR codes send longer messages, so they use a curve that needs more points than a line. This is the Reed-Solomon method.

**The 30%.** Dots are read in blocks of 8. The repair level sets roughly what share of all blocks can be wrong and still be fixed:

| Level | L (low) | M (medium) | Q (quartile) | H (high) |
|---|---|---|---|---|
| Repairable blocks | 7% | 15% | 25% | 30% |

Higher levels leave less room for the message. Finders have no backup, so covering one can stop the scan.

**The code in the picture** is at level H. It holds 44 blocks: 16 for the message (padded to fill them) and 28 for repair. At two per error, 28 can fix 14 wrong blocks, just over 30% of 44.

## Types of QR code

![[qr-types.png|700]]

*The message "HELLO" in the three current open types.*

| Type | Size in dots | Most digits | What sets it apart |
|---|---|---|---|
| **Open standards** | | | |
| QR Code (Model 2) | 21×21 to 177×177, in 40 sizes | 7,089 | The everyday code, and the one described above |
| Model 1 | 21×21 to 73×73, in 14 sizes | 1,167 | The 1994 original, now obsolete. No alignment squares, so it reads poorly when distorted. |
| Micro QR | 11×11 to 17×17, in 4 sizes | 35 | One finder, for tiny labels |
| rMQR | 7 to 17 tall, 27 to 139 wide, in 32 sizes | 361 | A strip for narrow spaces. One full finder and a small one in the opposite corner. |
| **Denso Wave's own** | | | |
| iQR | 9×9 to 422×422, or strips from 5×19 to 43×131 | | One finder. Packs the same message into about 30% less space, and adds a 50% repair level. |
| SQRC | | | Looks like a normal code, but part of the message is locked and needs a special reader with the key |
| Frame QR | | | Leaves a blank area in the middle for a picture, and has its own reader |
| **Special uses** | | | |
| tQR | | | On Tokyo subway train doors, so cameras can open the matching platform doors |
| Accessible QR | Same as QR Code | | Adds a dot-dash pattern at one corner, so apps for blind users, such as Seeing AI, can find it from about 1 m away |

Blank means no published figure was found. "Most digits" is for a message of only numbers at the lowest repair level.

Denso Wave invented the QR code. Micro QR has no H repair level, and its smallest size can only detect errors. rMQR has only M and H.

## Sources

- [QR code standard](https://law.resource.org/pub/us/cfr/ibr/inc/iec/iec.18004.2006.pdf)
- Types: Denso Wave on [Models 1 and 2](https://www.qrcode.com/en/codes/model12.html), [Micro QR](https://www.qrcode.com/en/codes/microqr.html), [rMQR](https://www.qrcode.com/en/codes/rmqr.html), [SQRC](https://www.denso-wave.com/en/system/qr/product/sqrc.html) and [Frame QR](https://www.denso-wave.com/en/system/qr/product/frame.html)
- [rMQR sizes and repair levels](https://en.wikipedia.org/wiki/Rectangular_Micro_QR_Code)
- iQR: [sizes](https://barcodeguide.seagullscientific.com/Content/Symbologies/iQR.htm), [space saving](https://free-barcode.com/barcode/barcode-types/iqr-code.asp)
- [tQR on the Toei Subway](https://japan.go.jp/kizuna/2024/05/2d_codes_at_toei_subway_stations.html)
- [Accessible QR](https://www.zappar.com/zapvision/accessible-qr-codes)
- [Model 1 and alignment squares](https://en.wikipedia.org/wiki/Qr_code)
