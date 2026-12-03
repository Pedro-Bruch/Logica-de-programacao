#O número 3025 possui a seguinte característica:
#a) 30 + 25 = 55
#b) 55 * 55 = 3025
#Desenvolva uma estrutura modular que verifica, através de uma função, e imprima todos os números de quatro
#algarismos (de 1000 até 9999) que apresentam tal característica.

def caract():
    numeros = []
    for i in range(1000, 10000):
        numeros = []
        dois_primeiros = i // 100
        dois_ultimos = i % 100
        soma = dois_primeiros + dois_ultimos
        mult = soma * soma
        if mult == i:
            numeros.append(i)
    print(numeros)
            
enter = input("Press enter..")
caract()
            
