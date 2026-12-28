---
tags: [reference-card, explained, computing, logic]
updated: 2026-12-28
summary: Key machines, ideas and programming languages from 1936 to 2022, plus Moore's law
written_by: ai
---
# Computation - Timeline

Explains part of my [[Computation]] card (card 4, back).

## Computing timeline

### Machines and ideas

| Year | What | Why it mattered |
|---|---|---|
| 1936 | Turing machine | Imagined machine that defined what can be computed by fixed steps |
| 1945 | ENIAC | Early general-purpose electronic computer |
| 1947 | Transistor | Tiny electric switch that [[Computation - Logic Gates\|logic gates]] are built from |
| 1952 | Compiler | Turns readable code into machine code, the numbers a processor runs. Date is Grace Hopper's A-0, a first step. |
| 1956 | Hard drive | Reach any data without winding a tape |
| 1958 | Microchip | Many transistors made as one piece |
| 1964 | Mouse | Pointing instead of typing |
| 1969 | ARPANET | The network that became the internet |
| 1971 | Email | Messages between computers, using @ |
| 1971 | Microprocessor | The part that runs programs, on one microchip |
| 1981 | IBM PC | Widely copied, so it became the standard |
| 1983 | TCP/IP | Shared rules for sending data between any networks |
| 1991 | The Web | Linked pages carried over the internet |
| 1991 | Linux | Free operating system core. Runs most servers and Android. |
| 1994 | QR code | Made to track car parts. See [[Computation - QR Codes]]. |
| 1997 | Wi-Fi | Networks without cables |
| 1999 | GPU | Graphics chip that does many small sums at once. Now used for AI. |
| 2007 | iPhone | Made touchscreen phones the norm |
| 2017 | Transformer | Design behind today's language models, built on [[Computation - Equations#Attention\|attention]] |
| 2022 | ChatGPT | Put a language model in public hands |

### Languages

| Year | Language | Known for | What it changed |
|---|---|---|---|
| 1947 | Assembly | Hardware | Kathleen Booth's short codes in place of raw machine code |
| 1957 | Fortran | Science | Formulas written like formulas |
| 1960 | COBOL | Business | English-like code. Banks still use it. |
| 1972 | C | Systems | Close to the hardware. Used to write operating systems. |
| 1974 | SQL | Data | Say what data you want, not how to find it |
| 1985 | C++ | Objects | C plus objects: data bundled with its code, like an account and its "withdraw" action |
| 1991 | Python | Clarity | Easy to read. The main language of AI. |
| 1993 | R | Statistics | Data analysis and charts built in |
| 1995 | PHP | Web pages | The server builds a page fresh for each visitor |
| 1995 | Java | Portability | Compiled once, runs anywhere that has Java |
| 1995 | JavaScript | The web | Runs inside every browser. Unrelated to Java. |
| 2000 | C# | .NET | Microsoft's answer to Java. Runs on its .NET toolkit. |
| 2009 | Go | Servers | Simple, handles many tasks at once |
| 2012 | TypeScript | Types | JavaScript that catches mix-ups, such as text where a number belongs |
| 2014 | Swift | Apple apps | Simpler than Apple's older Objective-C |
| 2015 | Rust | Safety | About as fast as C, but blocks bugs such as using deleted data |

## Moore's law

$$N = N_0\,2^{t/2\,\text{yr}}$$

The number of transistors on a chip doubles about every two years. It is a trend, not a law of nature, and it is slowing.

- $N_0$ is the starting count, and $N$ the count after time $t$.
- The exponent is $t$ divided by 2 years: the number of doublings.

*Example:* Intel's first microprocessor (1971) had about 2,300. By 2021, 25 doublings give $2{,}300 \times 2^{25} \approx 77$ billion. Apple's M1 Max (2021) came close, with 57 billion.

## Test yourself

How long does a 64-fold rise in transistors take under Moore's law?

*Answer:* 12 years: $64 = 2^6$, so 6 doublings.

## Sources

- [Timeline of programming languages](https://en.wikipedia.org/wiki/Timeline_of_programming_languages), Wikipedia (it lists SQL under 1972; 1974 is when it was first published)
- [Kathleen Booth and the first assembly language](https://mathshistory.st-andrews.ac.uk/Biographies/Booth_Kathleen/)
- [Transistor counts by chip](https://en.wikipedia.org/wiki/Transistor_count)
