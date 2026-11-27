#Desenvolva uma estrutura modular com uma função que recebe 
#através de parâmetro a cadeia de caracteres e retorna:
#● -1, se existir na cadeia pelo menos um caractere que não seja um caractere numérico e alfabético.
#● 0, se a quantidade de caracteres numéricos da cadeia for 
#maior ou igual a quantidade de caracteres alfabéticos.
#● 1, se a quantidade de caracteres alfabéticos da cadeia for maior que quantidade de caracteres numéricos
numero = []
letra = []
especial = []
def cadeia(x):
    for i in range(len(x)):
        if x[i].isalpha() == True:
            letra.append(x[i])
        elif x[i].isdigit() == True:
            numero.append(x[i])
        else:
            especial.append(x[i])
    
    if len(especial) != 0:
        return '-1'
    elif len(numero) >= len(letra):
        return '0'
    elif len(letra) > len(numero):
        return '1'            

frase = input("Digite uma frase: ")
resultado = cadeia(frase)
print(resultado)