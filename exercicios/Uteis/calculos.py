from rich import print

def soma(a,b):
    return a+b

def subtrair(a,b):
    return a-b

def multiplicar(a,b):
    return a*b

def dividir(a,b):
    if b == 0:
        raise ZeroDivisionError("Não é possível dividir por zero.")
    return a / b

def parouimpar(valor):
    if valor%2==0:
        return "Par" 
    else:
        return "Impar"