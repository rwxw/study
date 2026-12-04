# p33-q8 connection and waveform table

Source evidence: `figures/p33-q8.png` and `source-pages-hi/page-033.png`, both opened visually.

| source / node | destination |
|---|---|
| `Vdd` | D input of the positive-edge D flip-flop |
| input `v_i` | positive-edge clock input `C1` |
| flip-flop `Q` | series resistor `R` |
| resistor `R` | output node `v_o` |
| `v_o` | capacitor `C` to ground and feedback wire to active-high `Rst` |
| `Qbar` | open bubbled output stub |

The given `v_i` waveform contains one positive pulse. The `Q` and `v_o` axes are intentionally blank; no solution waveform or time constant is added.
