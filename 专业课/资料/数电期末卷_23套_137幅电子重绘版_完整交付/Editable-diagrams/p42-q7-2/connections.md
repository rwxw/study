# p42-q7-2 555 internal connection table

Source evidence: `figures/p42-q7-2.png` and `source-pages-hi/page-042.png`, both opened visually; the crop was enlarged 4x.

| source / node | destination |
|---|---|
| pin 8 `Vcc` | top of the three-series-5k divider |
| divider node `VR1` | pin 5 `Vco` and C1 non-inverting input |
| pin 6 threshold | C1 inverting input |
| pin 2 trigger | C2 non-inverting input |
| divider node `VR2` | C2 inverting input |
| C1 output `vC1` | NAND G1 input |
| C2 output `vC2` | NAND G2 input |
| pin 4 reset `RD` | G1 reset input and upper input of post-NAND G3 |
| G1/G2 | cross-coupled NAND latch; G1 output `Qbar`, G2 output `Q` |
| `Q` | lower input of G3 |
| G3 bubbled output | inverter G4 input and discharge-transistor base resistor |
| G4 bubbled output | pin 3 `vo` |
| pin 7 discharge | collector of TD; emitter to pin 1 ground |

The dashed IC boundary and all numbered external pins are retained. No external astable components or solved values are added.
