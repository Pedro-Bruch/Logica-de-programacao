#Dados dois vetores de tamanho N, diga se os mesmos possuem conteúdo igual.

vetor1 = []
vetor2 = []

while True:
    print("1 - Vetor 1")
    print("2 - Vetor 2")
    esc = int(input("Deseja adicionar em qual vetor?(0 para parar): "))
    if esc == 0:
        break
    num = float(input("Digite o número: "))
    
    if esc == 1:
        vetor1.append(num)
    elif esc == 2:
        vetor2.append(num)

if vetor1 == vetor2:
    print("Conteúdo igual")
else:
    print("Conteúdo diferente")
    
