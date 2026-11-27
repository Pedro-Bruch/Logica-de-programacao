#5- Faça um programa que receba a quantidade de peças vendidas por vendedor e
#armazene essas quantidades em um vetor. Receba também o preço da peça
#vendida de cada vendedor e armazene esses preços em outro vetor. Existem
#apenas dez vendedores e cada vendedor pode vender apenas um tipo de peça, isto
#é, para cada vendedor existe apenas um preço. Calcule e mostre a quantidade total
#de peças vendidas por todos os vendedores e para cada vendedor calcule e mostre
#o valor total da venda, isto é, a quantidade de peças * o preço da peça.

vendas = []
preco = []

for i in range(10):
    perg = int(input(f"Quantas peças o vendedor {i+1} vendeu?: "))
    vendas.append(perg)
    precoPeca = float(input(f"Digite o preço da peça vendida pelo vendedor {i+1}: "))
    preco.append(precoPeca)
    
    if len[preco] == precoPeca:
        print("Ja existe um vendedor com essa peça.")
        
    
print(f"O total vendido por todos os vendedores foi: {sum[vendas]}")
for i in range(10):
    print(f"O vendedor {i+1} vendeu no total R$ {vendas[i]*preco[i]}")
    
