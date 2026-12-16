# RA12_NOMBRE_PIXELADO_TURTLE

## ENUNCIADO

Programa en Python con el módulo **turtle** que dibuje tu nombre y apellidos completos como un cartel de letras pixeladas, cada una rellena de un color distinto. Toda la repetición del programa (recorrer el nombre, rellenar cada letra) se hace **únicamente con bucles `for`** — no se permite usar `while`.

### Paso 1 · Tu nombre

Guarda en una variable tu **nombre y apellidos completos**, tal como aparecen en tu documentación (DNI, tarjeta sanitaria...), convertidos a **mayúsculas**. Deben sumar, sin contar los espacios, **mínimo 20 letras**. Si tu nombre completo no llega a 20, añade un segundo apellido, un apodo, o lo que corresponda, hasta llegar al mínimo.

Para simplificar el diseño de las letras, sustituye las vocales con tilde y la letra `Ñ` por su versión sin acento (`Á`→`A`, `É`→`E`, `Í`→`I`, `Ó`→`O`, `Ú`→`U`, `Ñ`→`N`).

### Paso 2 · Diseña tu alfabeto en papel

En una hoja, dibuja una cuadrícula de **5 filas × 5 columnas** por cada **letra distinta** que aparezca en tu nombre (si una letra se repite, diséñala una sola vez). Marca con una X las celdas que deben quedar rellenas, de forma que, vista en conjunto, parezca la letra. Por ejemplo, la `A` y la `O` podrían quedar así:

```
 A           O
X X X X X   . X X X .
X . . . X   X . . . X
X X X X X   X . . . X
X . . . X   X . . . X
X . . . X   . X X X .
```

Haz una foto de este diseño: es parte de la entrega.

### Paso 3 · Codifica el alfabeto

Traduce cada letra diseñada a una lista de 5 cadenas de texto de 5 caracteres, usando `'#'` para una celda rellena y `'.'` para una celda vacía, y guarda todas las letras en un diccionario llamado `FUENTE`, donde la clave es la letra. Las dos letras del ejemplo quedarían así:

```python
FUENTE = {
    "A": ["#####",
          "#...#",
          "#####",
          "#...#",
          "#...#"],
    "O": [".###.",
          "#...#",
          "#...#",
          "#...#",
          ".###."],
    # ...añade aquí el resto de letras de tu nombre
}
```

### Paso 4 · Función que dibuja una letra

Escribe una función `dibujar_letra(letra, x, y, color, tam)` que dibuje con turtle la letra indicada, con su esquina superior izquierda en la posición `(x, y)`, con el color recibido y con cada celda de tamaño `tam`. La función debe usar **dos bucles `for` anidados**: uno recorre las 5 filas de la matriz de la letra, y dentro, otro recorre los 5 caracteres de cada fila. Cuando el carácter sea `'#'`, se dibuja en esa posición un cuadrado **relleno** (`begin_fill()` ... `end_fill()`) del color indicado; cuando sea `'.'`, no se dibuja nada.

### Paso 5 · Dibuja el nombre completo

Con un único bucle `for`, recorre todas las letras de tu nombre completo (incluidos los espacios, que simplemente se saltan sin dibujar nada) y, para cada letra, llama a `dibujar_letra()`:

- En la **posición X**, que avanza en cada vuelta del bucle según el ancho de una letra (déjale algo de separación a los espacios).
- Con un **color que cambia** en cada letra, tomado de una lista de colores de tu elección, usando el operador `%` para recorrerla cíclicamente (igual que en los ejercicios de Turtle de la sesión de funciones).

El resultado debe verse como un cartel con tu nombre completo en mayúsculas, formado por letras pixeladas y cada una rellena de un color distinto.

### Entrega

Todo en git:

- Código fuente comentado (`FUENTE`, `dibujar_letra()` y el bucle principal).
- Captura de pantalla del cartel final dibujado por turtle.
- Foto del diseño en papel de las letras (paso 2).

### Rúbrica

| Apartado | Puntos |
| --- | --- |
| Diseño en papel de las letras (paso 2) | 2 |
| Diccionario `FUENTE` completo y correcto | 2 |
| Función `dibujar_letra()` con los dos `for` anidados | 3 |
| Bucle principal: nombre completo dibujado con colores que cambian | 3 |

**FIN ENUNCIADO**

---

## DESAFÍO NCA

**Desafío Nº:** `RA12_NOMBRE_PIXELADO_TURTLE`

# Tu nombre en pixel art: un cartel con Turtle hecho a bucles `for`

Diseñar tu propio alfabeto de letras pixeladas y programar con Turtle un cartel que dibuje tu nombre y apellidos completos, letra a letra, cada una rellena de un color distinto, usando solo bucles `for` (sin `while`) para recorrer el nombre y para rellenar cada letra.

### Objetivos técnicos

- Diseñar un alfabeto propio de letras en una cuadrícula de píxeles (5×5) para las letras del propio nombre.
- Codificar ese alfabeto como estructura de datos en Python (diccionario de listas de cadenas).
- Programar con Turtle una función que dibuje una letra pixelada rellena de color, usando dos bucles `for` anidados.
- Recorrer con un único bucle `for` el nombre completo, posicionando cada letra y haciendo que el color cambie cíclicamente con el operador `%`.
- Resolver el ejercicio empleando exclusivamente bucles `for`, sin recurrir a `while`.

### Módulos implicados

- (CFGS Administración de Sistemas Informáticos en Red – ASIR, módulo PEP)

### Resultados de aprendizaje

- **RA1.** Reconoce la estructura de un programa informático, identificando y relacionando los elementos propios del lenguaje de programación utilizado.
- **RA2.** Escribe y depura código, analizando y utilizando las estructuras de control del lenguaje.

### Elementos transversales / competencias

Creatividad, diseño visual, pensamiento algorítmico, atención al detalle, identidad personal en el resultado

### Principios pedagógicos

Aprendizaje por la práctica, Construcción del pensamiento, Autonomía

### Sesiones

Acogida 1 · Explorar 1 · Idear 1 · Materializar 3 · Cierre 1 — **Total: 7 sesiones en 7 días**

---

### Fases

**Acogida** — 1 sesión
- Presentación del desafío: vas a convertir tu propio nombre en un cartel de pixel art dibujado por Turtle, diseñando tú mismo cada letra.

Observación: se plantea como un resultado personal y visual (el cartel llevará tu nombre), no como un ejercicio abstracto de bucles.

**Explorar** — 1 sesión
- Repasar los comandos básicos de Turtle (`forward`, `right`, `penup`/`pendown`, `goto`) y cómo rellenar una figura con `begin_fill()`/`end_fill()` y `color()` — pond. 2
- Repasar cómo recorrer una cadena de texto con `for`, y cómo guardar y consultar datos en listas y diccionarios — pond. 2
- Repasar los bucles `for` anidados y el uso del operador `%` para recorrer una lista de colores de forma cíclica — pond. 2

Observación: son los tres anclajes de la fase de materializar (dibujo relleno, recorrido del nombre, bucles anidados); se apoya en la teoría de Turtle ya vista en la sesión de funciones.

**Idear** — 1 sesión
- Diseñar en papel, en una cuadrícula de 5×5, el dibujo pixelado de cada letra distinta que aparezca en el propio nombre — pond. 2
- Elegir la paleta de colores y decidir cómo va a cambiar (por letra, por grupo de letras...) — pond. 1
- Planificar el tamaño del píxel y la separación entre letras para que el nombre completo quepa en la ventana de Turtle — pond. 1

Observación: el diseño en papel es el paso que más evita errores después; conviene revisar que cada letra sea reconocible antes de pasar a código.

**Materializar** — 3 sesiones
- Codificar el diccionario `FUENTE` con todas las letras diseñadas en el paso anterior — pond. 2
- Programar la función `dibujar_letra()` con los dos bucles `for` anidados que recorren filas y columnas de la letra — pond. 3
- Programar el bucle principal que recorre el nombre completo, posiciona cada letra y cicla los colores con `%` — pond. 3
- Ajustar tamaño y posición para que el cartel completo quepa en pantalla, y guardar la captura final — pond. 2

Observación: es la fase central; se evalúa que el programa use solo bucles `for` (ningún `while`), que el diccionario `FUENTE` sea correcto y que el nombre completo se dibuje entero, con colores que cambian letra a letra.

**Cierre** — 1 sesión
- Puesta en común: cada alumno enseña su cartel, comparando diseños de letras, paletas de colores y cómo ha resuelto el espaciado entre palabras.

Observación: al ser un ejercicio personal (cada cartel lleva un nombre distinto), la puesta en común compara soluciones muy variadas a partir del mismo código base.
