# RA12_NOMBRE_COLORES_TURTLE

## ENUNCIADO

Programa en Python con el módulo **turtle** que escriba tu nombre y apellidos completos en pantalla, letra a letra, con un cuadrado de color distinto detrás de cada una. Toda la repetición del programa se hace **únicamente con bucles `for`** — no se permite usar `while`.

### Paso 1 · Tu nombre

Guarda en una variable tu **nombre y apellidos completos**, tal como aparecen en tu documentación (DNI, tarjeta sanitaria...), convertidos a **mayúsculas**. Deben sumar, sin contar los espacios, **mínimo 20 letras**. Si tu nombre completo no llega a 20, añade un segundo apellido, un apodo, o lo que corresponda, hasta llegar al mínimo.

### Paso 2 · Un cuadrado de color por letra

Prepara una lista con varios colores, por ejemplo:

```python
colores = ["red", "orange", "gold", "green", "blue", "purple"]
```

Con un **bucle `for`**, recorre tu nombre completo **letra a letra** (usa `enumerate()` para tener a la vez la posición y la letra). Para cada letra que no sea un espacio:

1. Dibuja, en la posición actual, un **cuadrado relleno** del tamaño que elijas, con un color tomado de la lista `colores` de forma **cíclica** (usando el operador `%`, igual que en los ejercicios de Turtle de la sesión de funciones: `colores[i % len(colores)]`). Para dibujar el cuadrado usarás otro bucle `for` (4 vueltas de avanzar y girar 90°), dentro de un `begin_fill()` ... `end_fill()`.
2. Escribe la letra **dentro** del cuadrado, con `turtle.write()`, en un color que se lea bien sobre el fondo (por ejemplo, blanco o negro) y con una letra grande (`font=(..., 24, "bold")`). Ojo con la posición: al avanzar y girar a la derecha, el cuadrado se dibuja hacia abajo desde el punto donde lo empiezas, así que la letra va un poco **por debajo** de ese punto, no por encima — si no, queda sobre el fondo blanco y no se ve.
3. Avanza la posición para la siguiente letra. Si la letra es un espacio, simplemente avanza un poco más sin dibujar ningún cuadrado.

### Paso 3 · Que quepa en pantalla

Ajusta el tamaño del cuadrado y la posición inicial para que tu nombre completo se vea entero dentro de la ventana de Turtle, sin salirse por los lados.

### Entrega

Todo en git:

- Código fuente comentado.
- Captura de pantalla del resultado final.

### Rúbrica

| Apartado | Puntos |
| --- | --- |
| Bucle `for` que recorre el nombre completo letra a letra | 3 |
| Cuadrado de color de fondo (con su propio `for` de 4 lados y relleno) | 3 |
| Colores que cambian cíclicamente con `%` | 2 |
| Resultado legible, con el nombre completo (mínimo 20 letras) visible en pantalla | 2 |

**FIN ENUNCIADO**

---

## DESAFÍO NCA

**Desafío Nº:** `RA12_NOMBRE_COLORES_TURTLE`

# Tu nombre en colores: un cartel sencillo con Turtle y bucles `for`

Programar con Turtle un cartel que escriba el propio nombre y apellidos completos, letra a letra, con un cuadrado de color distinto detrás de cada una, usando únicamente bucles `for` (sin `while`) para recorrer el nombre y para dibujar cada cuadrado.

### Objetivos técnicos

- Recorrer con un bucle `for` (y `enumerate()`) cada letra del propio nombre completo.
- Dibujar con Turtle un cuadrado relleno de color, usando un segundo bucle `for` para sus cuatro lados y `begin_fill()`/`end_fill()` para el relleno.
- Hacer que el color de cada cuadrado cambie cíclicamente a lo largo del nombre, usando una lista de colores y el operador `%`.
- Combinar figuras dibujadas por Turtle (`forward`/`right`) con texto escrito por Turtle (`write()`).
- Resolver el ejercicio empleando exclusivamente bucles `for`.

### Módulos implicados

- (CFGS Administración de Sistemas Informáticos en Red – ASIR, módulo PEP)

### Resultados de aprendizaje

- **RA1.** Reconoce la estructura de un programa informático, identificando y relacionando los elementos propios del lenguaje de programación utilizado.
- **RA2.** Escribe y depura código, analizando y utilizando las estructuras de control del lenguaje.

### Elementos transversales / competencias

Pensamiento algorítmico, identidad personal en el resultado, atención al detalle

### Principios pedagógicos

Aprendizaje por la práctica, Construcción del pensamiento, Autonomía

### Sesiones

Acogida 1 · Explorar 1 · Idear 1 · Materializar 1 · Cierre 1 — **Total: 5 sesiones en 5 días**

---

### Fases

**Acogida** — 1 sesión
- Presentación del desafío: vas a ver tu propio nombre dibujado por Turtle, con un cuadrado de color distinto detrás de cada letra.

Observación: se plantea como un resultado personal y visual (el cartel llevará tu nombre), aunque el ejercicio en sí sea corto.

**Explorar** — 1 sesión
- Repasar cómo rellenar una figura dibujada por Turtle con `begin_fill()`/`end_fill()` y `color()`, y cómo escribir texto en pantalla con `write()` — pond. 2
- Repasar cómo recorrer una cadena de texto letra a letra con `for` y `enumerate()`, y cómo recorrer una lista de forma cíclica con el operador `%` — pond. 2

Observación: son los dos anclajes de la fase de materializar; se apoya en la teoría de Turtle ya vista en la sesión de funciones (los mismos cuadrados y el mismo ciclo de colores, aplicados ahora a un nombre en vez de a una figura geométrica).

**Idear** — 1 sesión
- Elegir la paleta de colores y el tamaño del cuadrado, calculando cuánto espacio ocupará el nombre completo para que quepa en la ventana de Turtle — pond. 2

Observación: es una planificación breve; con el tamaño de letra y de cuadrado decididos de antemano se evita tener que rehacer el dibujo varias veces.

**Materializar** — 1 sesión
- Programar el bucle `for` que recorre el nombre completo letra a letra con `enumerate()` — pond. 2
- Dibujar, para cada letra, el cuadrado relleno (con su propio `for` de 4 lados) en el color que toque según el ciclo de colores — pond. 3
- Escribir la letra encima del cuadrado con `write()` y comprobar que el nombre completo se ve entero en pantalla — pond. 2

Observación: se evalúa que el programa use solo bucles `for` (ningún `while`), que los colores cambien cíclicamente y que el nombre completo (mínimo 20 letras) quede visible y legible.

**Cierre** — 1 sesión
- Puesta en común: cada alumno enseña su cartel, comparando paletas de colores y cómo ha resuelto que el nombre quepa en pantalla.

Observación: al ser un ejercicio personal (cada cartel lleva un nombre distinto), la puesta en común compara soluciones muy parecidas en código pero distintas en resultado.
