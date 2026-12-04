#11.Desenvolva uma estrutura modular com a função para calcular e retornar o fatorial de um número.

def f_modular(x):
    
    for i in range(x, 1,-1):
        numero *= i
        
    return numero

        
    

nmr = int(input("Digite um número: "))
resultado = f_modular(nmr)
print(resultado)
        