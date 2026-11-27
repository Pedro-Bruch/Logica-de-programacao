#6.	Baseie-se na série de Fibonacci formada pela sequência: 
# 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, etc. 
# Desenvolver uma estrutura modular com uma função que 
# recebe através de parâmetro um número indicando a posição do termo e retorna o 
# valor correspondente na sequência de Fibonacci.

def sequencia(n):
    sequencia = [1, 1]
    for i in range(2, n):
        atual = sequencia[i-1] + sequencia[i-2]
        sequencia.append(atual)
        
    return sequencia[n - 1]

numero = int(input("Digite um número: "))
sequencia(numero)
resultado = sequencia(numero)
print(f'O número que está na posição {numero} é {resultado}')