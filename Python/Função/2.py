#2.	Desenvolver uma estrutura modular com uma função que recebe 
# através de parâmetro um número inteiro e retorna um 
# valor booleano indicando se o número é par ou não.

def verf_par(numero):
    if numero % 2 == 0:
        print("É par.")
    else:
        print("É ímpar.")

num = int(input("Digite um número: "))
verf_par(num)