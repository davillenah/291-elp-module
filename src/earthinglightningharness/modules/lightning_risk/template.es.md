# Introducción

Este documento evalúa la exposición de la estructura a las descargas atmosféricas, compara su riesgo con el tolerable y determina lo que protegen los captores con el método de la esfera rodante.

# Datos de diseño

Estructura de @@L@@ × @@W@@ m y @@H@@ m de altura, factor de ubicación @@CD@@. Densidad de descargas a tierra: @@NG@@ descargas por km² y año, @@NG_SOURCE@@. Riesgo tolerable: @@RT@@ por año. Nivel de protección @@LEVEL@@, esfera de @@SPHERE@@ m. Las probabilidades, las pérdidas, el factor de ubicación, el riesgo tolerable y el radio de la esfera los declara el proyecto y quedan pendientes de revisión.

# Metodología general de cálculo

$$A_d = L \, W + 2 \, (3 H)(L + W) + \pi \, (3 H)^2 \qquad N_D = N_g \, A_d \, C_d \cdot 10^{-6} \qquad R = \sum N_D \, P \, L$$

$$r = \sqrt{H_c \, (2 R_s - H_c)} - \sqrt{h \, (2 R_s - h)}$$

Donde:

- $A_d$: área de captación, en m²; $L$, $W$, $H$: largo, ancho y altura de la estructura, en m.
- $N_g$: densidad de descargas, por km² y año; $C_d$: factor de ubicación; $N_D$: eventos peligrosos por año.
- $P$, $L$: probabilidad de daño y pérdida de cada componente; $R$: riesgo, por año.
- $r$: radio protegido, en m, a la altura $h$; $H_c$: altura del captor, en m; $R_s$: radio de la esfera, en m.

# Desarrollo del cálculo

Área de captación: @@AD@@ m². Eventos peligrosos: @@ND@@ por año.

@@TABLE_RISK@@

@@TABLE_RADII@@

# Resultados

El riesgo total es @@TOTAL@@ por año frente al tolerable de @@RT@@: @@VERDICT@@

# Conclusiones

@@OPEN_MATTERS@@

# Referencias

- Datos de la estructura y del sitio declarados por el proyecto.

# Anexos

## Anexo A - Datos de entrada

Los datos de entrada son la estructura, las descargas del sitio, los componentes de riesgo y los captores.
