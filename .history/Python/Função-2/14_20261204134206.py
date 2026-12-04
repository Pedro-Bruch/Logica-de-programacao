#Fazer um algoritmo para um programa de apostas da LOTO. O algoritmo deverá ler, inicialmente, as cinco dezenas
#sorteadas e, a seguir, ler várias linhas, uma para cada aposta, contendo:
#● Número da aposta;
#● Quantidade de dezenas apostadas (no máximo, 10);
#● As dezenas apostadas.
#A última linha, que não entrará nos cálculos, conterá o número da aposta igual a zero.
#O algoritmo deverá escrever o número de todas as apostas que tiverem três, quatro ou cinco dezenas sorteadas e, 
#ao final, a quantidade de apostadores que fizeram o temo (três dezenas sorteadas), a quadra 
#(quatro dezenas sorteadas) e a quina (cinco dezenas sorteadas).
#Neste algoritmo, deverá ser utilizada uma sub-rotina que faça a avaliação do número de pontos de cada aposta.

def contar_acertos(dezenas_sorteadas, dezenas_apostadas):
      """
        Sub-rotina que avalia e retorna o número de pontos (acertos) de uma aposta.
        """
  acertos = 0
  for dezena in dezenas_apostadas:
    if dezena in dezenas_sorteadas:
      acertos += 1
  return acertos


def main():
  # 1. Leitura das 5 dezenas sorteadas
  print("Digite as 5 dezenas sorteadas separadas por espaço:")
  sorteadas = list(map(int, input().split()))

  # Contadores para o resumo final
  total_terno = 0
  total_quadra = 0
  total_quina = 0

  print("\nDigite as apostas no formato: [num_aposta] [qtd_dezenas] [dezenas...]")
  print("Para encerrar, digite 0 como número da aposta.")

  # 2. Loop para leitura de várias apostas
  while True:
    entrada = list(map(int, input().split()))

    # Verifica se a entrada não está vazia e pega o número da aposta
    if not entrada:
      continue

    num_aposta = entrada[0]

    # Condição de parada: número da aposta igual a zero
    if num_aposta == 0:
      break

    qtd_dezenas = entrada[1]
    # Fatia a lista para pegar exatamente a quantidade de dezenas informada
    apostadas = entrada[2 : 2 + qtd_dezenas]

    # Chamada da sub-rotina
    pontos = contar_acertos(sorteadas, apostadas)

    # 3. Verificação da premiação e exibição imediata das vencedoras
    if pontos == 3:
      print(f"Aposta nº {num_aposta} premiada! (Terno)")
      total_terno += 1
    elif pontos == 4:
      print(f"Aposta nº {num_aposta} premiada! (Quadra)")
      total_quadra += 1
    elif pontos == 5:
      print(f"Aposta nº {num_aposta} premiada! (Quina)")
      total_quina += 1

  # 4. Exibição do relatório final
  print("\n--- RESULTADO FINAL ---")
  print(f"Total de ganhadores no Terno (3 acertos): {total_terno}")
  print(f"Total de ganhadores na Quadra (4 acertos): {total_quadra}")
  print(f"Total de ganhadores na Quina (5 acertos): {total_quina}")


# Executa o programa principal
if __name__ == "__main__":
  main()
