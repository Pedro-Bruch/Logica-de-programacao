#4.	Desenvolver uma estrutura modular com uma função que recebe 
# através de parâmetro um número inteiro que corresponde a um mês do 
# ano e retorna com o nome desse mês. Por exemplo, se o mês enviado
# for 1 a função deverá retorna janeiro, se o mês enviado for 2 a função 
# deverá retornar fevereiro e assim por diante.

def mes(num):
    meses = ["janeiro", 'fevereiro', 'março', 'abril', 'maio', 'junho', 'julho','agosto','setembro','outubro','novembro','dezembro']
    if 1 <= num <= 12:
        return meses[num-1]
    return "Mês invalido"

    
num = int(input("Digite um número (1 a 12): "))
print(mes(num))