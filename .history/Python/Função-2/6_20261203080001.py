#Número perfeito é aquele cuja soma de seus divisores, exceto ele próprio, é igual ao número. 
#Exemplo: 6 é perfeito #porque 1 + 2 + 3 = 6. Desenvolva uma estrutura 
#modular que imprima os números perfeitos compreendidos entre 1 e 500.

def nmr_perfeito(x):
    divisores = []
    for i in range(x):
        if i % x == 0:
            if i == 0:
                continue
            elif i == x:
                continue
            elif i != 0:
                divisores.append(i)
        else:
            print("Esse número não é perfeito")
    perfeito = sum(divisores)
    return perfeito

numero = int(input("Digite um número: "))
resultado = nmr_perfeito(numero)
print(resultado)
        
