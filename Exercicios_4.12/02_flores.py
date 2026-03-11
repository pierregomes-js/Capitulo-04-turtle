import turtle


def main():


    bob = turtle.Turtle()

    flor(bob, 70, 60, 5)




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


def petala(t, r, a):

    #Pedir dois arcos
    for i in range(2):
        arco(t, r, a)
        #voltar a posição inicial
        t.lt(180 - a)

def flor(t, r, a, n):
    #n = número de pétalas
    for i in range(n):
        petala(t, r, a)
        # espaçamento é proporcional a quantidade de lados
        t.lt(360 / n)


main()
