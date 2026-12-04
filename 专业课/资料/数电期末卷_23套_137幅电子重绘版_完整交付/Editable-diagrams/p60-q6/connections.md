# p60-q6 connection and waveform table

Source evidence: `figures/p60-q6.png` and `source-pages-hi/page-060.png`, both opened visually.

| source / node | destination |
|---|---|
| +5 V | pins 4 and 8 of both 555 blocks; top of R |
| input `vI` | pins 6 and 2 of 555-I |
| 555-I pin 7 | open stub |
| 555-I pin 5 | 0.01 uF to ground |
| 555-I pin 3 | node A; 555-II pin 2 and PNP base |
| node B | R lower end, 555-II pins 7 and 6, capacitor C top, and PNP emitter |
| PNP collector | ground |
| 555-II pin 5 | 0.01 uF to ground |
| 555-II pin 3 | open output D |

The PNP arrow points toward the base, as in the source. Only the given ECG-like `vI` trace is reproduced; no A/B/D solution waveforms are added.
