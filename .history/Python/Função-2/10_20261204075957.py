def cifra_cesar(texto, casas):
    alfabeto = "abcdefghijklmnopqrstuvwxyz"
    casas = casas % 26
    cifra = alfabeto[casas:] + alfabeto[:casas]

    tabela = str.maketrans(
    alfabeto + alfabeto.upper(), cifra + cifra.upper()
    )
    return texto.translate(tabela)

texto = input("Digite um texto: ")
resultado = cifra_cesar(texto, 3)
print(resultado)


    