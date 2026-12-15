# Introduction

This document sets the least section of the protective conductor of each circuit and compares it with the designed one.

# Design data

The circuits, with the section and material of their line conductors, the material, insulation and arrangement of their protective conductor, the fault current and the clearing time of their protection, are declared by the project. Standard sections: @@SIZES@@ mm². The rules and the k values are those of the @@STANDARD@@.

# General calculation methodology

The section of the protective conductor is the larger of two:

- By the section $S$ of the line conductors: $S$ up to 16 mm², 16 mm² up to 35 mm² and $S/2$ above. If the protective conductor is of another material, each value is multiplied by $k_1 / k_2$.
- By the heating of the fault current, for clearing times between @@T_MIN@@ s and @@T_MAX@@ s:

$$S_{PE} \geq \frac{\sqrt{I^2 \, t}}{k}$$

Where:

- $I$: prospective fault current, r.m.s., in A.
- $t$: clearing time of the protective device, in s.
- $k$: factor of the protective conductor by its material, insulation and arrangement ($k_2$); $k_1$ is that of the line conductor.

The section found is raised to the next standard section.

# Calculation

@@TABLE@@

# Results

@@COUNT@@ circuits were checked; @@SHORT@@ have a protective conductor smaller than the least or than the largest section declared.

# Conclusions

@@OPEN_MATTERS@@

# References

- @@STANDARD@@.

# Annexes

## Annex A - Input data

The input data are the circuits, their conductors, the fault current and the clearing time of each, and the standard sections.
