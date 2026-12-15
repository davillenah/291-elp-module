# Introducción

Este documento determina las tensiones de contacto y de paso que una persona tolera durante la peor falla a tierra y verifica si la elevación de potencial de la puesta a tierra queda por debajo de ellas.

# Datos de diseño

Corriente de falla que circula por la puesta a tierra: @@FAULT@@ A, despejada en @@TIME@@ s. Resistividad superficial @@RHO_S@@ Ω·m con factor de capa @@CS@@. Persona de @@WEIGHT@@ kg (coeficiente @@K@@), resistencia del cuerpo @@RB@@ Ω. Resistencia de puesta a tierra: @@R@@ Ω, de la memoria de electrodos.

# Metodología general de cálculo

$$I_B = \frac{k}{\sqrt{t}} \qquad E_c = (R_B + f_c \, C_s \, \rho_s) \, I_B \qquad E_p = (R_B + f_p \, C_s \, \rho_s) \, I_B \qquad GPR = I_f \, R$$

Donde:

- $I_B$: corriente tolerable por el cuerpo, en A; $k$: coeficiente según el peso; $t$: tiempo de despeje, en s.
- $E_c$, $E_p$: tensiones de contacto y de paso tolerables, en V; $f_c$ = @@FT@@ y $f_p$ = @@FS@@.
- $R_B$: resistencia del cuerpo, en Ω; $C_s$: factor de capa superficial; $\rho_s$: resistividad superficial, en Ω·m.
- $GPR$: elevación de potencial, en V; $I_f$: corriente de falla, en A; $R$: resistencia de puesta a tierra, en Ω.

# Desarrollo del cálculo

$$I_B = \frac{@@K@@}{\sqrt{@@TIME@@}} = @@IB@@ \text{ A}$$

# Resultados

Tensión de contacto tolerable: @@TOUCH@@ V. Tensión de paso tolerable: @@STEP@@ V. Elevación de potencial: @@GPR@@ V; @@VERDICT@@

# Conclusiones

@@OPEN_MATTERS@@

# Referencias

- Resistencia de puesta a tierra de la memoria ELP-MC-02.

# Anexos

## Anexo A - Datos de entrada

Los datos de entrada son la falla, la superficie y el modelo del cuerpo humano.
