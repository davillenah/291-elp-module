# Introducción

Este documento define la resistividad del suelo con la que se diseña la puesta a tierra, a partir de las mediciones por el método de Wenner.

# Datos de diseño

Se tomaron @@READINGS@@ lecturas. Se adopta @@ADOPTION@@ de las resistividades aparentes, multiplicado por el factor estacional @@SEASONAL@@ que declara el proyecto.

# Metodología general de cálculo

Con cuatro electrodos en línea, separados una distancia $a$, la resistividad aparente de cada lectura es:

$$\rho = 2 \pi \, a \, R$$

Donde:

- $\rho$: resistividad aparente, en Ω·m.
- $a$: separación entre electrodos, en m.
- $R$: lectura del telurímetro, en Ω.

Cuando el proyecto lo pide, las lecturas se ajustan a un suelo de dos capas con la serie de imágenes:

$$\rho_a(a) = \rho_1 \left[ 1 + 4 \sum_{n=1}^{N} K^n \left( \frac{1}{\sqrt{1 + (2 n h / a)^2}} - \frac{1}{\sqrt{4 + (2 n h / a)^2}} \right) \right], \qquad K = \frac{\rho_2 - \rho_1}{\rho_2 + \rho_1}$$

Donde $\rho_1$ y $\rho_2$ son las resistividades de las capas superior e inferior, $h$ el espesor de la superior y $N$ los términos de la serie. Se prueban los espesores y factores $K$ que declara el proyecto y se elige el par de menor error relativo.

# Desarrollo del cálculo

@@TABLE_READINGS@@

# Resultados

La resistividad de diseño es @@DESIGN@@ Ω·m.

@@TWO_LAYER@@

# Conclusiones

@@OPEN_MATTERS@@

# Referencias

- Mediciones de resistividad del suelo entregadas por el proyecto.

# Anexos

## Anexo A - Datos de entrada

Los datos de entrada son las lecturas de Wenner, el criterio de adopción y el factor estacional.
