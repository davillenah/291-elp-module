# Introducción

Este documento calcula la resistencia de puesta a tierra de los electrodos proyectados y la compara con la máxima que admite el esquema de conexión a tierra.

# Datos de diseño

Resistividad del suelo: @@RHO@@ Ω·m, de la memoria de resistividad. Protección diferencial de @@RCD_MA@@ mA, tensión límite convencional @@UL@@ V, factor de adopción @@FACTOR@@ y resistencia máxima permanente @@LARGEST@@ Ω, declarados por el proyecto.

# Metodología general de cálculo

Jabalina vertical:

$$R = \frac{\rho}{2 \pi L} \left( \ln \frac{8 L}{d} - 1 \right)$$

Conductor horizontal enterrado:

$$R = \frac{\rho}{2 \pi L} \left( \ln \frac{4 L}{d} + \ln \frac{L}{h} - 2 + \frac{2 h}{L} - \frac{h^2}{L^2} + \frac{h^4}{2 L^4} \right)$$

Malla:

$$R = \rho \left[ \frac{1}{L} + \frac{1}{\sqrt{20 A}} \left( 1 + \frac{1}{1 + h \sqrt{20 / A}} \right) \right]$$

Donde:

- $\rho$: resistividad del suelo, en Ω·m.
- $L$: largo de la jabalina, del conductor o del conductor total de la malla, en m.
- $d$: diámetro, en m.
- $h$: profundidad de enterramiento, en m.
- $A$: área que cubre la malla, en m².

Las $n$ jabalinas en paralelo dan $R_1 / (n \, \eta)$, con $\eta$ el factor de utilización; electrodos distintos se combinan en paralelo. La resistencia máxima es $R_a = \min(k \, U_L / I_{\Delta n}; R_{máx})$.

# Desarrollo del cálculo

@@TABLE_PARTS@@

# Resultados

La resistencia de puesta a tierra es @@TOTAL@@ Ω y la máxima admitida es @@LIMIT@@ Ω: @@VERDICT@@.

# Conclusiones

@@OPEN_MATTERS@@

# Referencias

- Resistividad del suelo de la memoria ELP-MC-01.

# Anexos

## Anexo A - Datos de entrada

Los datos de entrada son los electrodos proyectados y los datos del esquema de conexión a tierra.
