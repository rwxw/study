# p40-q3 connection table

Source evidence: `figures/p40-q3.png` and `source-pages-hi/page-040.png`, both opened visually; the crop was enlarged 4x.

| source / node | destination |
|---|---|
| `Y` feedback | active-low LOAD input and COUNT input of the 74168 |
| `X` | UP control, active-low DOWN control, inverter input, and lower input of the 3-input NAND |
| common grounded net | active-low ENP, active-low ENT, D0 and D3 |
| inverter output `Xbar` | D1 and D2 |
| `CP` | positive-edge clock input |
| active-low TC output | upper input of final AND |
| Q1, Q2, X | three inputs of the lower NAND |
| lower NAND active-low output | lower input of final AND |
| final AND output | `Y` and the feedback loop to LOAD/COUNT |

Q0 and Q3 are open output stubs. Crossings without source junction dots remain unconnected.
