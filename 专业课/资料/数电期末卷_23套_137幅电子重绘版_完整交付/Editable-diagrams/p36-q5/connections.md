# p36-q5 connection and waveform table

Source evidence: `figures/p36-q5.png` and `source-pages-hi/page-036.png`, both opened visually; the feedback region was enlarged 6x.

| source / node | destination |
|---|---|
| `X` top rail | upper inputs of AND1, AND2, and output AND |
| AND1 output | D input of FF1 |
| AND2 output | D input of FF2 |
| common `CP` | negative-edge clock inputs of both D flip-flops |
| `Q2` | lower input of output AND; output AND drives `Y` |
| `Q1bar`, `Q2bar` | two right-side inputs of the left-facing NAND block |
| left-facing NAND bubbled output | lower input of AND2 and input of the left-facing inverter |
| inverter output | lower input of AND1 |

`Q1` is an open true-output stub. Only the given `CP` and `X` waveforms are reproduced; no Q/Y answer waveform is added.
