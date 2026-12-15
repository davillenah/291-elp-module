# Introducción

Este documento determina la sección mínima del conductor de protección de cada circuito y la compara con la proyectada.

# Datos de diseño

Los circuitos, con la sección y el material de sus conductores de línea, el material, la aislación y la disposición de su conductor de protección, la corriente de falla y el tiempo de despeje de su protección, los declara el proyecto. Secciones normalizadas: @@SIZES@@ mm². Las reglas y los valores de k son los de la @@STANDARD@@.

# Metodología general de cálculo

La sección del conductor de protección es la mayor de dos:

- Por la sección $S$ de los conductores de línea: $S$ hasta 16 mm², 16 mm² hasta 35 mm² y $S/2$ por encima. Si el conductor de protección es de otro material, cada valor se multiplica por $k_1 / k_2$.
- Por el calentamiento de la corriente de falla, para tiempos de despeje entre @@T_MIN@@ s y @@T_MAX@@ s:

$$S_{PE} \geq \frac{\sqrt{I^2 \, t}}{k}$$

Donde:

- $I$: corriente de falla presunta, valor eficaz, en A.
- $t$: tiempo de despeje del dispositivo de protección, en s.
- $k$: factor del conductor de protección según su material, su aislación y su disposición ($k_2$); $k_1$ es el del conductor de línea.

La sección resultante se lleva a la sección normalizada inmediata superior.

# Desarrollo del cálculo

@@TABLE@@

# Resultados

Se verificaron @@COUNT@@ circuitos; @@SHORT@@ tienen un conductor de protección menor que el mínimo o que la mayor sección declarada.

# Conclusiones

@@OPEN_MATTERS@@

# Referencias

- @@STANDARD@@.

# Anexos

## Anexo A - Datos de entrada

Los datos de entrada son los circuitos, sus conductores, la corriente de falla y el tiempo de despeje de cada uno, y las secciones normalizadas.
