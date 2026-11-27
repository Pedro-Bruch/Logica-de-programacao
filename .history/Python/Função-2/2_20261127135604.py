#Desenvolva uma função que recebe através de parâmetros, duas 
# cadeias de caracteres e retorna verdadeiro se as
#cadeias são iguais e falso caso contrário. Obs. fazer comparações
# “caractere por caractere” até definir o valor de retorno.

def igual(x, y):
    if len(x) != len(y):
        return False
    
    for i in range(len(x)):
        if x[i] != y[i]:
            return False
    
    return True
frase = input("Digite uma palavra: ")
frase2 = input("Digite outra palavra: ")
resultado = igual(frase, frase2)
print(resultado)