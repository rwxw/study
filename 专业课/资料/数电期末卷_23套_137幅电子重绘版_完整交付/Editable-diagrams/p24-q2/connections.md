# p24-q2 — source tracing before drawing

Evidence: actual crop and full page 024 opened; central region magnified twice. Source has six BJT devices, five resistors, four input clamp diodes and one output diode. Two base resistors have no printed names/values; leave them unnamed. The printed upper/lower pairs are T1/T1′ and T2′/T2. Do not add T3.

| component | terminal | net |
|---|---|---|
| T1 | E1 / E2 / B / C | A / B / upper unnamed resistor / T2′.B |
| T1′ | E1 / E2 / B / C | C / D / lower unnamed resistor / T2.B |
| two unnamed resistors | other terminal | VCC |
| T2′ and T2 | C | U (common collector net) |
| T2′ and T2 | E | L (common emitter net) |
| R2 | ends | VCC, U |
| R3 | ends | L, ground |
| T4 | B / C / E | U / R4 bottom / output-diode anode |
| R4 | ends | VCC, T4.C |
| output diode | anode / cathode | T4.E / Y |
| T5 | B / C / E | L / Y / ground |
| four input diodes | anodes / cathodes | ground / A,B,C,D respectively |

VCC feed to lower base resistor crosses upper T1 collector wire without a junction. U collector bus crosses T2′ emitter wire without a junction. All other common U/L/VCC/ground branch nodes are marked. Input and output branches remain open external terminals. No values inferred; no functional correction or simulation.
