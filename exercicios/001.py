from Uteis import aparencia
from Uteis import calculos
from rich import print

def verificar(resposta,a,b):
    if resposta==1:
        return calculos.multiplicar(a,b)
    elif resposta==2:
        return calculos.dividir(a,b)
    elif resposta==3:
        return calculos.soma(a,b)
    elif resposta==4:
        return calculos.subtrair(a,b)

def ler_numero(mensagem):
    while True:
        try:
            return float(input(mensagem).replace(",", "."))
        except ValueError:
            print("[red]Digite um número válido![/]")

aparencia.exibir("Calculadora")
valor1= ler_numero("Valor1: ")
valor2= ler_numero("Valor2: ")
aparencia.exibir("Oque Deseja Fazer com esses valores?",True)
metados= ["Multiplicacao","Divisao","Somar","Subtrair"]
aparencia.menu(metados)
while True:
    try:
        resp= int(input(": "))
    except ValueError:
        print("[red]ERRO! Digite um número inteiro.[/]")
    else: 
        if 1<=resp<=len(metados):
            break
        print("[red]Não tem esse valor! Tente novamente![/]")

try:
    resultado = verificar(resp, valor1, valor2)
except ZeroDivisionError as erro:
    print(f"[red]ERRO: {erro}[/]")
else:
    aparencia.exibir(
        f"Resultado: {resultado}\nO valor é {calculos.parouimpar(resultado)}"
    )