import turtle

def main():


    bob = turtle.Turtle()


    poligono(bob, 100, 5)


    turtle.mainloop()


def poligono(t, l, n):

    lado = 360 / n
    
    for i in range(n):
        t.fd(l)
        t.lt(lado)


main()