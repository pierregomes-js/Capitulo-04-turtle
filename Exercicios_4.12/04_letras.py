import turtle

def main():


    bob = turtle.Turtle()
    turtle.speed(70)

    #escolher a letra:
    v(bob, 100)


    


    turtle.mainloop()


#funções secundárias: 

def linha(t, l, n, a, d):
    
    for i in range(n):
        t.fd(l)
        if d == 'rt':
            t.rt(a)
        else:
            t.lt(a)


def volta(t, l):
    t.fd(l)
    t.rt(180)
    t.fd(l)


def arco(t, r, a, d):

    comprimento = (2 * 3.14 * r) * (a / 360)
    n_lados = int(comprimento / 3) + 1
    medida_lado = comprimento / n_lados
    medida_angulo = a / n_lados
    linha(t, medida_lado, n_lados , medida_angulo, d)


#letras:

def a(t, r):
    t.lt(60)
    t.fd(r)
    linha(t, r, 4, 120, 'rt')
    t.fd(r * 2)


def b(t, r):
    t.lt(90)
    t.fd(r * 2)
    t.rt(90)
    arco(t, r, 180, 'rt')
    t.lt(180)
    arco(t, r, 180, 'rt')
    t.rt(90)
    t.fd(r * 2)


def c(t, r):
    t.pu()
    t.lt(90)
    t.fd(r)
    t.lt(90)
    t.pd()
    arco(t, r, 180, 'lt')


def d(t, r):
    t.lt(90)
    t.fd(r * 2)
    t.rt(90)
    arco(t, r, 180, 'rt')


def e(t, r):
    volta(t, r)
    t.rt(90)
    t.fd(r)
    t.rt(90)
    volta(t, r)
    t.rt(90)
    linha(t, r, 2, 90, 'rt')


def f(t, r):
    t.lt(90)
    t.fd(r * 2)
    t.rt(90)
    volta(t, r)
    t.lt(90)
    linha(t, r, 2, 90, 'lt')


def g(t, r):
    t.pu()
    t.lt(45)
    t.fd(r)
    t.lt(90)
    t.pd()
    arco(t, r, 315, 'lt')
    t.lt(90)
    t.fd(r)


def h(t, r):
    t.lt(90)
    t.fd(r)
    volta(t, r)
    t.lt(90)
    linha(t, r, 2, 90, 'lt')
    t.lt(90)
    t.fd(r * 2)


def i(t, r):
    t.lt(90)
    t.fd(r * 2)


def j(t, r):
    t.rt(90)
    arco(t, r, 180, 'lt')
    t.fd(r * 2)


def k(t, r):
    t.lt(90)
    volta(t, r)
    t.lt(135)
    volta(t, r)
    t.lt(45)
    volta(t, r)
    t.rt(135)
    volta(t, r)


def l(t, r):
    volta(t, r)
    t.rt(90)
    t.fd(r * 2)


def m(t, r):
    t.lt(60)
    linha(t, r, 2, 120, 'rt')
    t.rt(120)
    linha(t, r, 2, 120, 'rt')


def n(t, r):
    t.lt(90)
    t.fd(r)
    t.rt(150)
    t.fd(r * 1.2)
    t.lt(150)
    t.fd(r)


def o(t, r):
    t.pu()
    t.fd(r)
    t.lt(90)
    t.pd()
    arco(t, r, 360, 'lt')


def p(t, r):
    t.lt(90)
    t.fd(r * 2)
    t.rt(90)
    arco(t, (r / 2), 180, 'rt')


def q(t, r):
    t.pu()
    t.rt(45)
    t.fd(r)
    t.lt(90)
    t.pd()
    arco(t, r, 360, 'lt')
    t.lt(90)
    t.fd(r / 2)
    t.lt(180)
    t.fd(r)


def r(t, r):
    t.lt(90)
    t.fd(r * 2)
    t.rt(90)
    arco(t, (r / 2), 180, 'rt')
    t.lt(135)
    t.fd(r * 1.2)

def s(t, r):
    t.pu()
    t.lt(180)
    t.fd(r)
    t.lt(90)
    t.pd()
    arco(t, (r / 2), 270, 'lt')
    arco(t, (r / 2), 270, 'rt')

def t(t, r):
    t.lt(90)
    t.fd(r * 2)
    t.lt(90)
    volta(t, r)
    t.fd(r)

def u(t, r):
    t.pu()
    t.lt(180)
    t.fd(r)
    t.lt(90)
    t.pd()
    t.fd(r)
    arco(t, r / 2, 180, 'lt')
    t.fd(r)

def v(t, r):
    for i in range(2):
        t.lt(120)
        volta(t, r)

def w(t, r):
    t.rt(60)
    linha(t, r, 2, 120, 'lt')
    t.lt(120)
    linha(t, r, 2, 120, 'lt')


def x(t, r):
    t.lt(60)
    linha(t, r, 2, 120, 'rt')
    t.rt(60)
    t.fd(r)
    volta(t, r)
    t.lt(120)
    t.fd(r)

def y(t, r):
    t.lt(60)
    t.fd(r)
    volta(t, r)
    t.rt(120)
    t.fd(r)

def z(t, r):
    t.fd(r)
    t.rt(135)
    t.fd(r * 1.2)
    t.lt(135)
    t.fd(r)








main()