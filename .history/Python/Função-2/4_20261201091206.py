#Desenvolva uma estrutura modular com uma função que recebe 
# através de parâmetro um número inteiro positivo e retorna à quantidade de dígitos deste número.

def qntd_numero(x):
    if x == 0:
        return 1
    
    numeros = 0
    while x > 0:
        x = x // 10
        numeros += 1
    return numeros


numero = int(input("Digite um número inteiro: "))
resultado = qntd_numero(numero)
print(resultado)