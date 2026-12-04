# p74-q8 connection table

Source evidence: `figures/p74-q8.png` and `source-pages-hi/page-074.png`, both opened visually; the 74LS194/74LS160 area was enlarged 4x.

## 1 MHz oscillator

| node | connections |
|---|---|
| `a` | G1 input, left feedback resistor, crystal/top series branch |
| `b` | G1 bubbled output, right side of first feedback resistor, left plate of middle capacitor |
| `c` | G2 input, left side of second feedback resistor, right plate of middle capacitor |
| `d = CP1` | G2 bubbled output, right side of second feedback resistor, right end of crystal-plus-capacitor top branch, 74LS160 CP |

There are two `R_F` resistors and two capacitors marked `C`; the crystal symbol is retained separately. The stated oscillator frequency is `f0=1 MHz`.

## NE555 oscillator and register/counter

| source / node | destination |
|---|---|
| `+5 V` | NE555 pins 8 and 4 only; the source shows an open upper stub on the top 47 kΩ resistor, not a supply connection |
| 2 kΩ potentiometer wiper | NE555 pin 7 |
| bottom 47 kΩ / 10 µF timing node | NE555 pins 6 and 2 |
| NE555 pin 1 | ground |
| NE555 pin 5 | 0.01 µF to ground |
| NE555 pin 3 (`CP2`) | 74LS194 CP |
| 74LS194 active-low reset | logic 1 |
| 74LS194 `S1` | ground / logic 0 |
| 74LS194 `S0` | logic 1 |
| 74LS194 `D0`–`D3` | open terminals |
| 74LS194 `Q0`–`Q3` | 74LS160 `D0`–`D3`, respectively |
| 74LS194 `Q3` | additionally loops to `DIR` |
| oscillator `CP1` | 74LS160 CP |
| logic 1 | 74LS160 ET, EP, and active-low reset |
| 74LS160 `Q0`–`Q3` | open terminals |
| 74LS160 carry `C` | output `Y` and inverter input |
| inverter bubbled output | 74LS160 active-low load `LD` |

No omitted data inputs, supply wires, or output states were inferred.
# Main-agent enlarged-source correction

The potentiometer wiper routes around the left and across the top to pin7; it is not connected through the resistor body to pin7. The upper 47k resistor has only a visible open upper stub in the original; its crossing of that wiper wire has no dot. Do not silently add VCC to that stub. VCC is shown on pins8/4 only. This source defect is retained rather than completing a conventional astable by assumption. Pins CP of the shift register and counter have no source edge triangle, so none is added. Original 0.01uF bypass and 10uF timing capacitor are separate. Final redraw still requires main-agent visual inspection; original topology is not certified by compilation.

