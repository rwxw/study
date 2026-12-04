# p42-q7-1 connection and waveform table

Source evidence: `figures/p42-q7-1.png` and `source-pages-hi/page-042.png`, both opened visually.

| source / node | destination |
|---|---|
| `VDD` | resistor R, whose lower node is `v_i2` |
| `v_i2` | upper input of NAND G1 and left plate of capacitor C |
| `v_i1` | lower input of NAND G1 |
| G1 output | node `v_o1` and input of inverter G2 |
| G2 bubbled output | right plate of C (feedback to `v_i2`) |

Only the given `v_i1` waveform (normally high with two negative pulses) is reproduced. No `v_i2` or `v_o1` answer waveform is added.
