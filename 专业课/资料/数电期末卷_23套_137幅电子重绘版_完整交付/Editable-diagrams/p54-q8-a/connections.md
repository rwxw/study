# p54-q8-a connection table

Source evidence: `figures/p54-q8-a.png` and `source-pages-hi/page-054.png`, both opened visually; the circuit was enlarged 4x.

| source / node | destination |
|---|---|
| Schmitt NAND input 1 | constant 1 |
| Schmitt NAND input 2 / `VA` | capacitor C to ground and 10k feedback resistor from `VB` |
| Schmitt NAND bubbled output `VB` | 74161 positive-edge CP and the 10k feedback resistor |
| constant 1 | EP and ET |
| Q0–Q3 | four inputs of the upper NAND; Q2 and Q3 enter bubbled inputs as drawn |
| upper NAND bubbled output | active-low LD input |
| D0 | ground |
| D1, D2, D3, active-low CR | constant 1 |
| counter C | open output `VC` |

No waveform answers are added.
