#3.	Desenvolver uma estrutura modular com uma função 
# que recebe através de parâmetro dois números inteiros e 
# retorna um valor booleano indicando se o primeiro número 
# é múltiplo do segundo.

def multiplo(num1, num2):
    if num1 % num2 == 0:
        mult = True
        print(mult)
    else:
        mult = False
        print(mult)

num1 = int(input("Digite um número: "))
num2 = int(input("Digite outro número: "))
multiplo(num1, num2)