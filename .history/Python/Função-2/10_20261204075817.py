def cifra_cesar_simples(texto, deslocamento):
    alfabeto = "abcdefghijklmnopqrstuvwxyz"
    deslocamento = deslocamento % 26
    cifra = alfabeto[deslocamento:] + alfabeto[:deslocamento]

    tabela = str.maketrans(
    alfabeto + alfabeto.upper(), cifra + cifra.upper()
    )
    return texto.translate(tabela)


print(cifra_cesar_simples("Ola, Mundo!", 3)) 
    