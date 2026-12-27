---
tags: [reference-card, explained, computing, logic]
updated: 2026-12-27
summary: What each part of a QR code does, and what the code on the card says.
written_by: ai
---
# Computation - QR Codes

Explains this section of my card: [[Computation#QR code anatomy|QR code anatomy]]. Part of [[Computation - Overview]].

| Part | Why it is there |
|---|---|
| Finder | Three corners, so the scanner knows position and which way is up. Its 1:1:3:1:1 pattern of dark and light reads the same from any angle. |
| Timing | Alternating squares, to count rows and columns |
| Format | States the error correction level and the mask. Stored twice, since nothing else can be read without it. |
| Data | The message plus repair data |
| Alignment | Corrects for curved or tilted surfaces. Larger codes have more of them. |

**The mask** is a checkerboard-like pattern flipped onto the data so there are no large blank areas to confuse the scanner.

**The repair trick** is Reed–Solomon coding, also used on CDs and by space probes. Two points fix a line. If I send you five points on the same line and one is wrong, you can spot it and fix it. QR codes do this with higher curves.

**The 30%** applies to the highest of four levels (L 7%, M 15%, Q 25%, H 30%). It means 30% of the data blocks, not any 30% of the picture. Cover a finder square and it may not scan at all. More repair data also means less room for the message.

**The code on your card** decodes as "DC CARD 4". It uses level H, so the 30% is true of the code it describes.

## Sources

- [ISO/IEC 18004, the QR code standard](https://law.resource.org/pub/us/cfr/ibr/inc/iec/iec.18004.2006.pdf)
