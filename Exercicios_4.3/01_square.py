import turtle

def main():


    bob = turtle.Turtle()


    quadrado(bob)


    turtle.mainloop()


def quadrado(t):
    for i in range(4):
        t.fd(100)
        t.lt(90)


main()
