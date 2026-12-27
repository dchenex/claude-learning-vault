---
tags: [reference-card, explained, music, acoustics]
updated: 2026-12-27
summary: Pitch, harmonics, voices, loudness and time
written_by: ai
---
# Music - Sound and Rhythm

Explains my [[Music]] card (card 4, front). See also [[Music - Keys and Chords]].

## Notes in hertz

Hertz is vibrations per second. A4 is set at 440, and the rest are counted from it, $n$ semitones up or down:

$$f = 440 \times 2^{n/12}$$

An octave doubles the frequency. Splitting it into 12 equal ratios (**equal temperament**) makes each semitone $2^{1/12} = 1.06$, about 6% higher.

*Example:* C4 is 9 semitones below A4:

$$440 \times 2^{-9/12} = 262\ \text{Hz}$$

For another octave, double or halve: A5 is 880, A3 is 220.

## Harmonics of a string

A string fixed at both ends can only vibrate in whole humps. With $n$ humps it vibrates $n$ times as fast:

$$f_n = n f_1$$

On an A string at 110 Hz:

| Harmonic | Hz | Note |
|---|---|---|
| 1 | 110 | A, the root |
| 2 | 220 | A, an octave up |
| 3 | 330 | E, a fifth above that |
| 4 | 440 | A, two octaves up |

**A plucked string plays them all at once.** The mix of strengths is **timbre**, a big part of why a guitar and a flute sound different on the same note.

**Try it.** Touch a string lightly over the 12th fret and pluck. That holds the midpoint still, so only the even harmonics sound, and you hear the octave.

## Voices (typical range)

The number is the octave, and C4 is middle C. Each range on the card is two octaves, and each voice starts a few notes above the last:

$$\text{E2} \to \text{A2} \to \text{C3} \to \text{F3} \to \text{A3} \to \text{C4}$$

That is bass, baritone, tenor, alto, mezzo-soprano, soprano. Neighbors overlap a lot: C4 (middle C) is on every range.

- **Choirs** usually have four parts: soprano, alto, tenor and bass. Baritones and mezzos sit between them, and are the most common natural voices.
- **Use it to pick a key.** Find a song's lowest and highest notes. If they sit near the top of your range, move the song down. If it spans C4 to C5, a baritone (top A4) must lower it by at least 3 semitones.

## Sound facts

**Decibels are a log scale.** Every 10 dB is 10 times the sound power, but sounds only about twice as loud. Talk (60) to a concert (100):

$$10^{(100-60)/10} = 10{,}000 \text{ times the power}$$

**0 dB** is about the quietest sound people can hear, not silence. At **130 dB** sound hurts, but damage starts much lower. The NIOSH limit is 8 hours at 85 dB, halved for every 3 dB more, so a 100 dB concert is safe for about 15 minutes without earplugs.

**Speed of sound** is 343 m/s at 20 °C. The [[Engineering]] card says 340 because it uses 15 °C.

**Range of the ear.** Speed divided by frequency gives wavelength:

$$\lambda = \frac{v}{f}$$

That runs from 17 m at 20 Hz to 17 mm at 20 kHz. The top end drops with age.

## Rhythm

**Reading the drawings.** Each change halves the length:

| Note | Looks like | Its rest |
|---|---|---|
| Whole | Open oval | Block hanging from a line |
| Half | Open, with a stem | Block sitting on a line |
| Quarter | Filled, with a stem | Zigzag |
| 8th | One flag | One hook |
| 16th | Two flags | Two hooks |

**Dot:** adds half. A dotted half note is $2 + 1 = 3$ beats.

**Time signature:** the top says how many, the bottom says of what (4 for quarter notes, 8 for eighths).

- **4/4:** ONE two three four
- **3/4:** ONE two three
- **6/8:** ONE two three FOUR five six. Two groups of three give a jig its bounce.

3/4 and 6/8 both hold six eighth notes. The grouping is the difference. In 6/8 you tap your foot twice a bar, on a dotted quarter, not on the quarter note the card's beat counts assume.

**Tempo** is beats per minute. At 120, a beat lasts half a second. The Italian words cover ranges, and the card gives a typical value: *largo* is slow and broad, *andante* a walking pace, *allegro* lively, *presto* very fast.

## Test yourself

1. What is the frequency of E5, a fifth (7 semitones) above A4?
2. How many beats is a dotted quarter note?

## Answers

1. $440 \times 2^{7/12} = 659$ Hz
2. $1 + \frac12 = 1\frac12$

## Sources

- [Noise exposure](https://www.cdc.gov/niosh/noise/prevent/understand.html), NIOSH
