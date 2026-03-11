import turtle


def main():


    bob = turtle.Turtle()
    turtle.speed(50)

    raio = 25
    bob.pu()
    bob.fd(raio)
    bob.lt(90)
    bob.pd()
    arco(bob, raio, 90, 'lt')
    arco(bob, raio, 90, 'lt')
    arco(bob, (raio * 2), 90, 'lt')
    arco(bob, (raio * 3), 90, 'lt')
    arco(bob, (raio * 5), 90, 'lt')
    arco(bob, (raio * 8), 90, 'lt')


    turtle.mainloop()


def linha(t, l, n, a, d):
    
    for i in range(n):
        t.fd(l)
        if d == 'rt':
            t.rt(a)
        else:
            t.lt(a)



def arco(t, r, a, d):

    comprimento = (2 * 3.14 * r) * (a / 360)
    n_lados = int(comprimento / 3) + 1
    medida_lado = comprimento / n_lados
    medida_angulo = a / n_lados
    linha(t, medida_lado, n_lados , medida_angulo, d)




main()