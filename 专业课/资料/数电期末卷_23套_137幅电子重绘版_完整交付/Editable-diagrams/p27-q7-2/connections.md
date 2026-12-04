# p27-q7-2 — two 555 diagrams and wave axes

Actual crop and full page 027 opened. Left external monostable: VCC→R→VC; VC joins 6 TH, 7 D, and timing C upper plate. C lower plate→ground. VCC also 4 reset-bar and 8 VCC. Separate open input uI→2 TR-bar (crosses VC conductor without junction). 3 OUT→open uO. 5 CO→0.01µF capacitor→ground; 1→ground. No capacitance for timing C or value for R inferred.

Right internal diagram uses own source network, unlike p21: VCC8→three 5kΩ divider→ground1, taps VR1/VR2. CO5 and C1+→VR1; TH6→C1−; TR2→C2+; C2−→VR2. Upper G1 NAND has C1-out, R_D4 and Q feedback. Lower G2 NAND has C2-out and Qbar feedback. Qbar→G2 feedback; Q→G1 feedback and G3 lower input. R_D also→G3 upper input. G3 NAND output drives G4 inverter AND base resistor→TD.B. G4 output→3 vO. TD.C→7 DISC, TD.E→ground. Keep output labels vC1,vC2, Q/Qbar, all original pins. Three divider resistors and unnamed base resistor. The printed top right label is R_D (no added overbar).

Given uI negative pulse above two empty uO,uC axes. Reproduce given input only, do not fill requested answer waveforms. All axes origin O and time t retained. No simulation.
