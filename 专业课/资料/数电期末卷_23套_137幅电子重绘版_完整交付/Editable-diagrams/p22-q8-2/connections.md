# p22-q8-2 connection and waveform table

Source evidence: `figures/p22-q8-2.png` and `source-pages-hi/page-022.png`, both opened visually.

| element / node | connection |
|---|---|
| NOR upper input | external trigger `v_i` |
| NOR lower input | feedback node `v_R` |
| NOR output | node `v_{O1}`, then inverter input |
| inverter output | node `v_O`; branches down to the right plate of capacitor `C` |
| capacitor `C` | series-connected between `v_R` (left plate) and `v_O` (right plate); the capacitor is not bypassed by a wire |
| resistor `R` | from `v_R` to ground |
| `v_C` annotation | voltage arrow below the capacitor points left as in the source |

The given input waveform `v_i` contains one low-going pulse from `V_DD` to approximately `0 V`. The four axes for `v_{O1}`, `v_R`, `v_C`, and `v_O` are intentionally blank; no answer waveform or transition timing is added.
