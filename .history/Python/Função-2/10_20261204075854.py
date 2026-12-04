def cifra_cesar_simples(texto, casas):
    alfabeto = "abcdefghijklmnopqrstuvwxyz"
    casas = casas % 26
    cifra = alfabeto[casas:] + alfabeto[:casas]

    tabela = str.maketrans(
    alfabeto + alfabeto.upper(), cifra + cifra.upper()
    )
    return texto.translate(tabela)


x
print(cifra_cesar_simples(x, 3)) 
    