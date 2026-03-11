import turtle
import math


def main():


    bob = turtle.Turtle()


    conjunto_de_fatias(bob, 100, 7)


    


    turtle.mainloop()


def fatias(t, l, angulo):

    hipotenusa_isoceles = l * math.sin( (angulo * 3.14 )/ 180 )

    
    t.rt(angulo)
    t.fd(l)
    t.lt(angulo + 90)
    t.fd(hipotenusa_isoceles * 2)
    t.lt(angulo + 90)
    t.fd(l)
    t.lt(180 - angulo)

def conjunto_de_fatias(t, l, n):
    angulo = 360 / n
    for i in range(n):
        fatias(t, l, angulo / 2)
        t.lt(angulo)





main()
