#1.	Desenvolver uma estrutura modular com um 
# procedimento que recebe através de parâmetro um 
# número inteiro e apresenta a tabuada deste número. 

def tabuada(numero):
    for i in range(11):
        print(numero*i)

num = int(input("Digite o número: "))
tabuada(num)