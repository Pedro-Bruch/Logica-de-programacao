#2- Análise de Números Pares e Ímpares
#Crie um programa que leia 20 números inteiros.
#Requisitos:
#uma função que conte números pares
#uma função que conte números ímpares
#uma função que calcule a soma dos pares
#O programa deve exibir todas as análises.

par = 0
impar = 0
somaPar = 0

def pares(x):
    global par
    if x % 2 == 0:
        par += 1
    else:
        return

def impares(x):
    global impar
    if x % 2 != 0:
        impar += 1
    else:
        return
def soma_Par(x):
    global somaPar
    if x % 2 == 0:
        somaPar += x
    else:
        return

for i in range(20):
    numero = int(input("Digite um número: "))
    pares(numero)
    impares(numero)
    soma_Par(numero)
print(par)
print(impar)
print(somaPar)
    