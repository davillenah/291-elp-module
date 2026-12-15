# Introduction

This document sets the soil resistivity the earthing is designed with, from the measurements by the Wenner method.

# Design data

@@READINGS@@ readings were taken. @@ADOPTION@@ of the apparent resistivities is adopted, multiplied by the seasonal factor @@SEASONAL@@ the project declares.

# General calculation methodology

With four electrodes in line, a distance $a$ apart, the apparent resistivity of each reading is:

$$\rho = 2 \pi \, a \, R$$

Where:

- $\rho$: apparent resistivity, in Ω·m.
- $a$: spacing of the electrodes, in m.
- $R$: reading of the earth tester, in Ω.

When the project asks for it, the readings are fitted to a two-layer earth with the image series:

$$\rho_a(a) = \rho_1 \left[ 1 + 4 \sum_{n=1}^{N} K^n \left( \frac{1}{\sqrt{1 + (2 n h / a)^2}} - \frac{1}{\sqrt{4 + (2 n h / a)^2}} \right) \right], \qquad K = \frac{\rho_2 - \rho_1}{\rho_2 + \rho_1}$$

Where $\rho_1$ and $\rho_2$ are the resistivities of the upper and lower layers, $h$ the thickness of the upper one and $N$ the terms of the series. The thicknesses and factors $K$ the project declares are tried and the pair with the least relative error is chosen.

# Calculation

@@TABLE_READINGS@@

# Results

The design resistivity is @@DESIGN@@ Ω·m.

@@TWO_LAYER@@

# Conclusions

@@OPEN_MATTERS@@

# References

- Soil resistivity measurements handed over by the project.

# Annexes

## Annex A - Input data

The input data are the Wenner readings, the adoption rule and the seasonal factor.
