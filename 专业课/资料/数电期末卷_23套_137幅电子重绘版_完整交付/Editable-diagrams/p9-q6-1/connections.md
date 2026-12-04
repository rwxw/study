# p9-q6-1 connection table

Source evidence: `figures/p9-q6-1.png` and 300 dpi `source-pages-hi/page-009.png`, visually retraced after QA rejection of the first draft.

| element | terminal | net / disposition |
|---|---|---|
| SRG4 / 74194 | active-low `R_D` | constant `1` |
| SRG4 / 74194 | `S0` | branch from the same constant-1 junction |
| SRG4 / 74194 | `S1` | long outer return from the MUX output |
| SRG4 / 74194 | `C4`, secondary clock mark | common `CP`, both positive-edge triangles |
| left inverter `1` | input | constant `1` |
| left inverter `1` | active-low output | `D_SR` |
| SRG4 / 74194 | `D0` | ground |
| SRG4 / 74194 | `D1` | open left input |
| SRG4 / 74194 | `D2` | ground, common with `D0` |
| SRG4 / 74194 | `D3` | open left input |
| SRG4 / 74194 | `D_SL` | independent open left input |
| four parallel input rows | internal marking | all four are `3,4D` as printed |
| SRG4 / 74194 | `Q0` | input of the right-side inverter `1` |
| SRG4 / 74194 | `Q1` | short open output stub |
| SRG4 / 74194 | `Q2` | MUX `S1` |
| SRG4 / 74194 | `Q3` | MUX `S0`; the same junction also has the long downward open branch |
| right-side inverter `1` | input | `Q0` |
| right-side inverter `1` | active-low output | one common net to MUX `D1` and `D2` |
| MUX | active-low `EN` | ground |
| MUX | `D0` | ground |
| MUX | `D1`, `D2` | common right-inverter output net |
| MUX | `D3` | ground |
| MUX | output | long outer return to SRG4 `S1` |

All source terminals are now accounted for. The prior claim that the MUX bundle was unresolved was incorrect and has been withdrawn. No package pinout or unseen component was added; no electrical simulation was performed.
