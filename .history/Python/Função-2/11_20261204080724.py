#11.Desenvolva uma estrutura modular com a função para calcular e retornar o fatorial de um número.

def f_modular(x):
    numero = 1
    final = 0
    while True:
        if x != numero:
            x *= numero
            numero += 1
        else:
            break
    return x

nmr = int(input("Digite um número: "))
resultado = f_modular(nmr)
print(resultado)
        