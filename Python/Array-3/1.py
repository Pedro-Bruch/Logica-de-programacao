#1 - Faça um programa que receba a temperatura média de cada mês do ano e
#armazene-as em um vetor. Calcule e mostre a maior e a menor temperatura do ano
#e em que mês elas ocorreram (mostrar o mês por extenso: 1- Janeiro, 2 –
#Fevereiro). Desconsidere empates.

mes = ["janeiro","fevereiro", "marco", "abril", "maio", "junho", "julho", 'agosto', 'setembro', 'outubro', 'novembro', 'dezembro']
tempMes = []
maior = 0
menor = None

for i in mes:
    temp = float(input(f"Digite a temperatura média de {i}: "))
    tempMes.append(temp)
    
    if i == 'janeiro':
        maior = temp
        mesMaior = 'janeiro'
        menor = temp
        mesMenor = 'janeiro'        
    elif temp > maior:
        maior = temp
        mesMaior = i        
    elif temp < menor:
        menor = temp
        mesMenor = i
        
print(f"\nA maior temperatura ocorreu em {mesMaior}, com a temperatura de {maior}º")
print(f"\nA maior temperatura ocorreu em {mesMenor}, com a temperatura de {menor}º")

        
    
    
        
    
    