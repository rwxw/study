# p66-q8 connection and waveform table

Source evidence: `figures/p66-q8.png` and `source-pages-hi/page-066.png`, both opened visually; the crop was enlarged 3x.

| source / node | destination |
|---|---|
| crystal/C1/C2/1k/inverter network | source clock, then final inverter output `CP` |
| `CP` | positive-edge clocks of FF1 and FF2, and lower input of the NOR (`>=1` with bubbled output) |
| FF2 `Q2bar` | FF1 D input |
| FF1 `Q1` | FF2 D input, FF2 active-low reset, NOR upper input, and Q1 test point |
| FF1 active-low reset | constant 1 |
| NOR bubbled output | node `Z` |
| +5 V | LED and series R down to node Z |

Q1 and Q2 true outputs retain their open test stubs. Only the source CP waveform is given; the dashed Q1/Q2/Z answer lines remain blank.
