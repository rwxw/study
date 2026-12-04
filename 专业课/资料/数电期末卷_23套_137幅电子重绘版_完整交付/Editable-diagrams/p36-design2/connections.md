# p36-design2 connection table

Source evidence: `figures/p36-design2.png` and `source-pages-hi/page-036.png`, both opened visually; the circuit was enlarged 4x.

| source / node | destination |
|---|---|
| inverter output feedback | tied J and K inputs of the negative-edge JK flip-flop |
| `CP` | negative-edge clock |
| flip-flop `Q` | series capacitor `C1`, then node `u_i` |
| `Vcc` | R1 to `u_i`; clamp diode D to `u_i`; R2 to discharge node; 555 pins 4 and 8 |
| `u_i` | 555 trigger pin 2 |
| R2 lower node | 555 discharge pin 7 and threshold pin 6 |
| threshold node / pin 6 | capacitor C2 to ground |
| 555 control pin 5 | 0.01 uF capacitor to ground |
| 555 pin 1 | ground |
| 555 pin 3 (`u_o`) | inverter input; inverter output returns to tied J/K net |

The flip-flop complementary output is an open bubbled stub. No waveform solution is added.
