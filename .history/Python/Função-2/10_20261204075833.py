def cifra_cesar_simples(texto, casas):
    alfabeto = "abcdefghijklmnopqrstuvwxyz"
    casas = casas % 26
    cifra = alfabeto[casas:] + alfabeto[:casas]

    tabela = str.maketrans(
    alfabeto + alfabeto.upper(), cifra + cifra.upper()
    )
    return texto.translate(tabela)


print(cifra_cesar_simples("Ola, Mundo!", 3)) 
    