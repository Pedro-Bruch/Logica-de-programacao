#11.Desenvolva uma estrutura modular com a função para calcular e retornar o fatorial de um número.

def f_modular(x):
    numero = 1
    while x != 0:
        if x != numero:
            x *= numero
            numero += 1
        else:
            break
    
        