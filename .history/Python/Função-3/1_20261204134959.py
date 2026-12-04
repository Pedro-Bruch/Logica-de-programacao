#1- Escreva uma função em que receba como parâmetro uma lista de números e 
#retorne o número que mais se repete na lista.

lista = []

def repete(x):
    maisRepete = max(x, key=x.count)
    return maisRepete
while True:
    numero = int(input("Digite um número (0 para parar): "))
    if numero == 0:
        break
    lista.append(numero)

print(repete(lista))

