import turtle


def main():


    bob = turtle.Turtle()


    arco(bob, 100, 180)


    turtle.mainloop()


def linha(t, l, n, a):
    

    for i in range(n):
        t.fd(l)
        t.lt(a)



def arco(t, r, a):

    comprimento = (2 * 3.14 * r) * (a / 360)
    n_lados = int(comprimento / 3) + 1
    medida_lado = comprimento / n_lados
    medida_angulo = a / n_lados
    linha(t, medida_lado, n_lados , medida_angulo)


main()