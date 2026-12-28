---
tags: [reference-card, explained, music, acoustics]
updated: 2026-12-28
summary: Turning notes into hertz, what each interval ratio means and sounds like, and why strings produce those ratios.
written_by: ai
---
# Music - Frequencies, Intervals and Harmonics

Explains part of my [[Music]] card (card 4, front). See also [[Music - Circle of Fifths]], [[Music - Chords]], [[Music - Sound and Hearing]].

The ear compares pitches by the ratio of their frequencies. Doubling is always an octave.

## Notes in hertz

$$f = 440 \times 2^{n/12}$$

$f$ is the note's frequency in hertz (Hz), vibrations per second. $n$ is its distance in semitones from A4, which is set at 440 Hz. A semitone is one piano key, black keys included, or one guitar fret. ♯ (sharp) raises a note one semitone and ♭ (flat) lowers it one.

*Example:* C4 is 9 semitones below A4, so $n = -9$ and $f = 440 \times 2^{-9/12} = 262$ Hz.

**Why 12 and 2.** An octave doubles the frequency, split into 12 equal ratios. Each semitone multiplies by $2^{1/12} \approx 1.06$.

**The 4 in A4 is the octave number.** It goes up at each C: B3, then C4 (middle C). The card shows octave 4. For others, double or halve: A5 is 880, A3 is 220.

## Intervals

An interval is the distance between two notes. The ratio 3:2 means the upper note vibrates 3 times for every 2 of the lower. Simple ratios sound smooth because the waves line up often. Complex ones like 45:32 sound tense.

Names count scale notes, not semitones, with both ends included: C to G is a 5th (C D E F G) but 7 semitones. For the same number, major is one semitone wider than minor. 4ths, 5ths and octaves have one main size, called perfect. The tritone, three major 2nds wide, falls between the 4th and 5th.

| Semitones | Interval | Ratio | Tune (first jump unless noted) |
|---|---|---|---|
| 1 | minor 2nd | 16:15 | *Jaws* |
| 2 | major 2nd | 9:8 | "Frère Jacques" |
| 3 | minor 3rd | 6:5 | "Greensleeves" |
| 4 | major 3rd | 5:4 | "When the Saints" |
| 5 | perfect 4th | 4:3 | "Here Comes the Bride" |
| 6 | tritone | 45:32 | *The Simpsons* |
| 7 | perfect 5th | 3:2 | "Twinkle Twinkle" (between the words) |
| 8 | minor 6th | 8:5 | *Love Story* theme (downward) |
| 9 | major 6th | 5:3 | "My Bonnie" |
| 10 | minor 7th | 9:5 | "Somewhere" (*West Side Story*) |
| 11 | major 7th | 15:8 | "Take On Me" (chorus) |
| 12 | octave | 2:1 | "Over the Rainbow" |

**A piano only comes close,** because its semitones are all equal. A major 3rd above A4 is $440 \times 5/4 = 550$ Hz by ratio, but $440 \times 2^{4/12} = 554$ Hz on a piano.

## Harmonics of a string

A string's ends can't move, so it vibrates in a whole number of humps. With $k$ humps, each is $1/k$ as long and vibrates $k$ times as fast:

$$f_k = k f_1$$

$f_1$ is the lowest frequency, the root, and $f_k$ is the $k$th harmonic. On an A string at 110 Hz:

| Harmonic | Hz | Above the root |
|---|---|---|
| 1 | 110 | root |
| 2 | 220 | octave |
| 3 | 330 | octave + fifth ("+ fifth" on the card) |
| 4 | 440 | 2 octaves |

**The simple ratios appear here.** Harmonics 2 and 1 are an octave (2:1), 3 and 2 a 5th (3:2), 4 and 3 a 4th (4:3). A plucked string plays many harmonics at once, and their mix is why a guitar and a flute sound different on the same note.

## Test yourself

1. What is the frequency of D5, 5 semitones above A4?
2. You touch a string lightly at its midpoint (the 12th fret) and pluck. What do you hear?

**Answers**

1. $440 \times 2^{5/12} = 587$ Hz
2. The octave. Only the even harmonics are still at the midpoint, and the lowest is number 2.

## Sources

- [Interval recognition](https://en.wikipedia.org/wiki/Interval_recognition), Wikipedia, for the tunes
