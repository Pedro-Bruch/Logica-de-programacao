#5.	Desenvolver uma estrutura modular com uma 
# função que recebe através de parâmetro um 
# número inteiro e retorna o fatorial deste número.

def fatorial(num):
    resultado = 1
    for i in range(num):
        resultado *= (i + 1)
    return resultado

numero = int(input("Digite o número: "))
fatorial(numero)
resultado = fatorial(numero)
print(f"O fatorial de {numero} é {resultado}")