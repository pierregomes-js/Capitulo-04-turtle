import turtle

def main():


    bob = turtle.Turtle()


    quadrado(bob, 100)


    turtle.mainloop()


def quadrado(t, l):
    for i in range(4):
        t.fd(l)
        t.lt(90)


main()