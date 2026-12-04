# p10-q7-2 connection table

Source evidence: `figures/p10-q7-2.png` and 300 dpi `source-pages-hi/page-010.png`, both opened visually. This figure contains the external monostable, the original gate-level 555 internal diagram, and the given `Vi` waveform.

## External circuit

| element | terminal | net |
|---|---|---|
| `R1 = 1 kOhm` | left | `Vi` |
| `R1` | right | transistor `T` base |
| transistor `T` | emitter | ground / 0 V rail |
| transistor `T` | collector | timing node |
| `R2 = 1 MOhm` | top | `+9 V` |
| `R2` | bottom | timing node |
| `C = 0.22 uF` | top | timing node, labelled `Vc` |
| `C` | bottom | ground |
| external 555 | pin 6 (`THR`) | timing node |
| external 555 | pin 2 (`TR`) | timing node |
| external 555 | pin 4 (`RESET`) | `+9 V` |
| external 555 | pin 8 (`VCC`) | `+9 V` |
| external 555 | pin 7 (`DISC`) | open stub as printed |
| external 555 | pin 3 | `Vo` |
| external 555 | pin 1 | ground |
| external 555 | pin 5 | `0.1 uF` to ground |

## Gate-level 555 internal diagram

| element | terminal | net |
|---|---|---|
| upper 5 kOhm divider resistor | top | pin 8 / `VCC` |
| upper 5 kOhm divider resistor | bottom | upper reference `VB1`, also pin 5 / `VCO` |
| middle 5 kOhm divider resistor | top | `VB1` |
| middle 5 kOhm divider resistor | bottom | lower reference `VB2` |
| lower 5 kOhm divider resistor | top | `VB2` |
| lower 5 kOhm divider resistor | bottom | pin 1 / ground |
| comparator `C1` | `+` | upper reference `VB1` |
| comparator `C1` | `-` | pin 6 / threshold input `vI1` |
| comparator `C1` | output `vC1` | upper cross-coupled NAND `G2` |
| comparator `C2` | `+` | pin 2 / trigger input `vI2` |
| comparator `C2` | `-` | lower reference `VB2` |
| comparator `C2` | output `vC2` | lower cross-coupled NAND `G3` |
| latch `G2` | second input | feedback from `G3` output `Q` |
| latch `G2` | third input | pin 4 reset `R0` |
| latch `G2` | output | active-low `Qbar`; feedback only to `G3` |
| latch `G3` | other input | feedback from `G2` output `Qbar` |
| latch `G3` | output | `Q`; feedback to `G2` |
| NAND `G4` | inputs | pin 4 reset `R0` and latch `Q` path, as printed |
| NAND `G4` | output | common node feeding inverter `G1` and discharge-transistor base resistor |
| inverter `G1` | output | pin 3 / `vo` |
| discharge transistor `TD` | collector | pin 7 / `DISC` |
| discharge transistor `TD` | emitter | pin 1 / ground |
| discharge transistor `TD` | base | via resistor from the `G4` output node |

The required comparator polarities are explicit in the TeX: `C1+ = VB1`, `C1- = pin 6`, `C2+ = pin 2`, and `C2- = VB2`. The original NAND-latch/output/discharge network is redrawn at gate level; it is not replaced by an RS functional box. Only the given `Vi` waveform is included; no requested `Vo` or `Vc` answer waveform is filled. No electrical simulation was attempted.

Main-agent QA rejected the first agent rendition: timing capacitor shorted by a wire, base and pin1 leads disconnected, wrong reset/Qbar network. Main-agent rebuilt the source, using named nets and explicit divider-crossing jumps; upper NAND G2 now has the three original inputs reset/C1/Q, G4 has reset/Q. Rectangular resistor style matches this exact source.
