#Desenvolva uma estrutura modular com uma função que recebe através 
# de parâmetro uma cadeia de caracteres e retorna verdadeiro 
# se “todos” os caracteres alfabéticos da cadeia são minúsculos e falso caso contrário.

def minuscula(x):
    minuscula = x.islower()
    if x == x.islower():
        return False
    else:
        return True
    
palavra = input("Digite uma palavra: ")
minuscula(palavra)
resultado = minuscula(palavra)
print(resultado)
