#Número perfeito é aquele cuja soma de seus divisores, exceto ele próprio, é igual ao número. 
#Exemplo: 6 é perfeito #porque 1 + 2 + 3 = 6. Desenvolva uma estrutura 
#modular que imprima os números perfeitos compreendidos entre 1 e 500.

def nmr_perfeito():
    numeros = []
    for i in range(1, 501):
        soma = []
        for j in range(i):
            if j % i == 0:
                if j == 1:
                    break
                if j != i:
                    soma.append(j)
        if sum(soma) == i:
            numeros.append(i)
    print(numeros)

oi = input("Clique enter...")
                
                

        
