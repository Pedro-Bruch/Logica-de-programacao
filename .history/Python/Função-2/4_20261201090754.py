#Desenvolva uma estrutura modular com uma função que recebe 
# através de parâmetro um número inteiro positivo e retorna à quantidade de dígitos deste número.

def qntd_numero(len)(x):
    numeros = 0
    for i in x:
        numeros += 1
    return numeros

numero = int(input("Digite um número inteiro: "))
resultado = qntd_numero(numero)
print(resultado)