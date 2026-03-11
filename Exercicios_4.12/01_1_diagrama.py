import turtle


def main():
    print('Execução função main. ')


    bob = turtle.Turtle()


    circulo(bob, 100)


    turtle.mainloop()


def poligono(t, l, n):
    print('Execução função poligono. ')

    lado = 360 / n
    
    for i in range(n):
        t.fd(l)
        t.lt(lado)


def circulo(t, r):
    print('Execução função círculo. ')

    circunferencia = 2 * 3.14 * r
    n_lados = int(circunferencia / 3) + 1
    comprimento = circunferencia / n_lados
    poligono(t, comprimento, n_lados)


main()