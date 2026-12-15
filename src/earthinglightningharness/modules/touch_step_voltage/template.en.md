# Introduction

This document sets the touch and step voltages a person can stand during the worst earth fault and checks whether the rise of earth potential stays under them.

# Design data

Fault current flowing through the earthing: @@FAULT@@ A, cleared in @@TIME@@ s. Surface resistivity @@RHO_S@@ Ω·m with layer factor @@CS@@. Person of @@WEIGHT@@ kg (coefficient @@K@@), body resistance @@RB@@ Ω. Resistance to earth: @@R@@ Ω, from the electrodes report.

# General calculation methodology

$$I_B = \frac{k}{\sqrt{t}} \qquad E_t = (R_B + f_t \, C_s \, \rho_s) \, I_B \qquad E_s = (R_B + f_s \, C_s \, \rho_s) \, I_B \qquad GPR = I_f \, R$$

Where:

- $I_B$: current the body tolerates, in A; $k$: coefficient by weight; $t$: clearing time, in s.
- $E_t$, $E_s$: tolerable touch and step voltages, in V; $f_t$ = @@FT@@ and $f_s$ = @@FS@@.
- $R_B$: body resistance, in Ω; $C_s$: surface layer factor; $\rho_s$: surface resistivity, in Ω·m.
- $GPR$: rise of earth potential, in V; $I_f$: fault current, in A; $R$: resistance to earth, in Ω.

# Calculation

$$I_B = \frac{@@K@@}{\sqrt{@@TIME@@}} = @@IB@@ \text{ A}$$

# Results

Tolerable touch voltage: @@TOUCH@@ V. Tolerable step voltage: @@STEP@@ V. Rise of earth potential: @@GPR@@ V; @@VERDICT@@

# Conclusions

@@OPEN_MATTERS@@

# References

- Resistance to earth of report ELP-MC-02.

# Annexes

## Annex A - Input data

The input data are the fault, the surface and the model of the human body.
