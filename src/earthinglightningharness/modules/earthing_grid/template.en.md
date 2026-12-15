# Introduction

This document calculates the resistance to earth of the designed electrodes and compares it with the largest the earthing system allows.

# Design data

Soil resistivity: @@RHO@@ Ω·m, from the resistivity report. Residual current protection of @@RCD_MA@@ mA, conventional touch voltage limit @@UL@@ V, adoption factor @@FACTOR@@ and permanent largest resistance @@LARGEST@@ Ω, declared by the project.

# General calculation methodology

Vertical rod:

$$R = \frac{\rho}{2 \pi L} \left( \ln \frac{8 L}{d} - 1 \right)$$

Buried horizontal conductor:

$$R = \frac{\rho}{2 \pi L} \left( \ln \frac{4 L}{d} + \ln \frac{L}{h} - 2 + \frac{2 h}{L} - \frac{h^2}{L^2} + \frac{h^4}{2 L^4} \right)$$

Grid:

$$R = \rho \left[ \frac{1}{L} + \frac{1}{\sqrt{20 A}} \left( 1 + \frac{1}{1 + h \sqrt{20 / A}} \right) \right]$$

Where:

- $\rho$: soil resistivity, in Ω·m.
- $L$: length of the rod, of the conductor or of the whole conductor of the grid, in m.
- $d$: diameter, in m.
- $h$: burial depth, in m.
- $A$: area the grid covers, in m².

The $n$ rods in parallel give $R_1 / (n \, \eta)$, with $\eta$ the utilisation factor; different electrodes combine in parallel. The largest resistance is $R_a = \min(k \, U_L / I_{\Delta n}; R_{max})$.

# Calculation

@@TABLE_PARTS@@

# Results

The resistance to earth is @@TOTAL@@ Ω and the largest allowed is @@LIMIT@@ Ω: it @@VERDICT@@.

# Conclusions

@@OPEN_MATTERS@@

# References

- Soil resistivity of report ELP-MC-01.

# Annexes

## Annex A - Input data

The input data are the designed electrodes and the data of the earthing system.
