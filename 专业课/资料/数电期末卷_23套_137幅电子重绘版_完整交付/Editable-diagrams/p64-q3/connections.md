# p64-q3 connection table

Source evidence: `figures/p64-q3.png` and `source-pages-hi/page-064.png`, both opened visually; the crop was enlarged 4x.

| source / node | destination |
|---|---|
| constant 1 | 74161 EP, ET, active-low RD |
| `CLK` | positive-edge CP |
| 74161 carry `C` (true output) | feedback to the bubbled upper input of the AND |
| input `R` | lower input of the AND |
| AND output | active-low LD input of 74161 |
| D0–D3 | ground |
| Q0, Q1, Q2 | 74151 select inputs A0, A1, A2 |
| Q3 | 74151 data input D5 |
| 74151 D0,D1,D2,D4 and active-low S | ground |
| 74151 D3,D6,D7 | constant 1 |
| 74151 true output | `Y`; complementary output open |

The feedback is from the 74161 `C` true terminal; the inversion bubble belongs to the AND upper input, not to C.
