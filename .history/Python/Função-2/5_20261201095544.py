#Desenvolva uma estrutura modular que imprima os números primos 
# compreendidos entre 10 e 100. Implemente uma função que verifica se um dado número é primo ou não.

def primo(x):
    if x <= 1:
        return False
    
    elif x != 2 and x % 2 == 0:
        return False
    elif x % 3 == 0 or x % 5 == 0 or x % 7 == 0 or x % 11 == 0:
        return False
    else:
        return True
        
numero = int(input("Digite um número: "))
resultado = primo(numero)
print(resultado)