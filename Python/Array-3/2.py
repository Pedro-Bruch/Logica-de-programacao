#2 - Determinada empresa vende 10 artigos diferentes. Para cada artigo, a empresa
#o identifica com um código numérico e o preço de venda. Faça um algoritmo para ler
#os 10 artigos e exibir o código e o preço dos 3 artigos mais caros da empresa.

artigoPreco = []
artigoCodigo = []
carosPreco = []
carosCodigo = []

for i in range(10):
  codNum = int(input("Digite o código numérico: "))
  preco = float(input("Digite o preço: "))

  artigoPreco.append(preco)
  artigoCodigo.append(codNum)


for i in range(3):
    maior_preco = max(artigoPreco)  
    posicao = artigoPreco.index(maior_preco)    
    
    carosPreco.append(artigoPreco.pop(posicao))
    carosCodigo.append(artigoCodigo.pop(posicao))

print(f"O artigo mais caro é: {carosCodigo[0]}, com o preço de: R${carosPreco[0]}")
print(f"O artigo mais caro é: {carosCodigo[1]}, com o preço de: R${carosPreco[1]}")
print(f"O artigo mais caro é: {carosCodigo[2]}, com o preço de: R${carosPreco[2]}")