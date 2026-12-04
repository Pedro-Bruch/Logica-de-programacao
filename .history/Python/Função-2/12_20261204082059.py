#12.Desenvolva uma estrutura modular com a função para determinar e retornar o n-ésimo termo da sequência de
#Fibonacci.
def fibonacci(n):
    sequencia = [1, 1]
    for i in range(2, n):
        atual = sequencia[i-1] + sequencia[i-2]
        sequencia.append(atual)
        
    return sequencia[n - 1]

numero = int(input("Digite um número: "))
sequencia(numero)
resultado = sequencia(numero)
print(f'O número que está na posição {numero} é {resultado}')