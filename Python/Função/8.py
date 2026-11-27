#8.	Desenvolver uma estrutura modular com uma função que calcula e retorna o peso ideal, 
# utilizando as seguintes fórmulas:
#●	Para homens: (72.7 * Alt) - 58;
#●	Para mulheres: (62.1 * Alt) - 44.7.
#Obs. No corpo do programa principal deve-se obter os dados de entrada: sexo e altura (em metros).

def pesoIdeal_masc(alt):
    peso = (72.7 * alt) - 58
    return peso
def pesoIdeal_fem(alt):
    peso = (62.1 * alt) - 44.7
    return peso
    
sexo = input("Digite seu sexo (F/M): ").lower()
altura = float(input("Digite sua altura (em m): "))

if sexo == 'm':
    pesoIdeal_masc(altura)
    resultado = pesoIdeal_masc(altura)
if sexo == 'f':
    pesoIdeal_fem(altura)
    resultado = pesoIdeal_fem(altura)
print(f'O seu peso ideal é {resultado}kg')