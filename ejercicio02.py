# Ejercicio 02 - Calculadora simple (funciones)
def sumar(a,b): return a+b
def restar(a,b): return a-b
def multiplicar(a,b): return a*b
def dividir(a,b):
    if b==0: raise ValueError('Division por cero')
    return a/b
if __name__ == '__main__':
    print('5 + 3 =', sumar(5,3))
    print('10 / 2 =', dividir(10,2))
