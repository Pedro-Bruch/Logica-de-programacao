#7.	Desenvolver uma estrutura modular com uma função que calcula e retorna 
# o Gasto Energético Basal (GEB), utilizando as seguintes fórmulas:
#●	Para os homens: GEB = 66.47 + (13.75 * PC) + (5 * Alt) – (6.76 * I);
#●	Para as mulheres: GEB = 655.1 + (9.56 * PC) + (1.85 * Alt) – (4.67 * I);
#Onde: PC- Peso Corporal em “kg”; Alt- altura em “cm” e I- Idade. Obs. 
# No corpo do programa principal deve-se obter os dados de entrada: 
# sexo, peso corporal, altura e idade e a função deverá receber estes dados através de 
# parâmetros retornando o gasto energético basal calculado.

def geb_masc(x,y,z):
    geb = 66.47 + (13.75 * x) + (5 * y) - (6.76 * z)
    return geb
def geb_fem(x,y,z):
    geb = 65.51 + (9.56 * x) + (1.85 * y) - (4.67 * z)
    return geb

sexo = input("Qual seu sexo? (M/F): ").lower()
pc = float(input("Digite seu peso(em kg): "))
alt = float(input("Digite sua altura(em cm): "))
i = int(input("Digite sua idade: "))

if sexo == 'm':
    geb_masc(pc,alt,i)
    resultado = geb_masc(pc,alt,i)
elif sexo == 'f':
    geb_fem(pc,alt,i)
    resultado = geb_fem(pc,alt,i)


print("De acordo com seu sexo, seu geb é: ", resultado)


