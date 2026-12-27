---
tags: [reference-card, explained, music, acoustics]
updated: 2026-12-27
summary: What decibels mean, how long loud sound is safe, the speed of sound, and the range of the ear.
written_by: ai
---
# Music - Sound and Hearing

Explains part of my [[Music]] card (card 4, front). See also [[Music - Frequencies, Intervals and Harmonics]].

## Sound facts

**Every 10 dB is 10 times the sound power, but sounds only about twice as loud.**

| Sound | dB |
|---|---|
| Quietest most people can hear | 0 |
| Whisper | 30 |
| Talk | 60 |
| Concert | 100 |
| Pain | 130 |

To compare two sounds at levels $L_1$ and $L_2$ in dB:

$$\text{power ratio} = 10^{(L_2 - L_1)/10}$$

*Example:* talk to a concert is 40 dB, so $10^{40/10} = 10{,}000$ times the power. That is four steps of 10 dB, so about $2^4 = 16$ times as loud.

**Safe listening time.** Damage starts well below pain. NIOSH, the US workplace safety research agency, recommends at most 8 hours at 85 dB, halved for every 3 dB more, because 3 dB doubles the power ($10^{3/10} \approx 2$). A 100 dB concert is 15 dB over, five halvings, so the limit without earplugs is $8\ \text{h} / 2^5 = 15$ minutes.

**Speed of sound** in air is 343 m/s at 20 °C, rising about 0.6 m/s per °C. The [[Engineering]] card's 340 is for 15 °C.

**Range of the ear.** 20 Hz (low) to 20 kHz (high) for a healthy young ear. The top drops with age. Wavelength is speed over frequency, $\lambda = v/f$: $343/20 = 17$ m for the lowest sound and $343/20{,}000 = 0.017$ m (17 mm) for the highest.

## Test yourself

1. How much more power has talk than a whisper, and how much louder does it sound?
2. How long is a 94 dB workshop safe without earplugs?

**Answers**

1. 30 dB more: $10^3 = 1000$ times the power, about $2^3 = 8$ times as loud
2. 9 dB over is three halvings: 1 hour

## Sources

- [Noise exposure](https://www.cdc.gov/niosh/noise/prevent/understand.html), NIOSH (85 dB for 8 hours, 3 dB steps)
