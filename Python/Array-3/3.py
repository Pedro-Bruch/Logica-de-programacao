#3- Faça um algoritmo que, para um vetor X de 15 elementos inteiros, transforme
#para zero todos os elementos que receberem valores negativos, em seguida, exiba
#o vetor com as alterações.

vetor = []

for i in range(15):
    num = float(input("Digite um número: "))
    if num < 0:
        num = 0
    vetor.append(num)

print("Lista organizada: ",vetor)