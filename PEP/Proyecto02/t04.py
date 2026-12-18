import turtle

t = turtle.Turtle()
t.speed(0)

colores = ["red", "orange", "gold", "green","blue","purple"]

def cuadrado(lado):
    for i in range(4):
        t.forward(lado)
        t.right(90)

cambiamos el cuadrado por triangulos y 
diferentes poligonos y cambiamos tambien
los angulos.

for i in range(120):
    t.color(colores[i % len(colores)])
    cuadrado(100)+    t.right(3)

turtle.done()