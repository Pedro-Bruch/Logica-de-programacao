def nota_final(a,b,c,d,):
    notas = [a,b,c,d]
    nota = min[notas]
    notas = notas.remove(nota)
    nota_final = sum(notas)
    return nota_final

def conceito(x):
    if x >= 0 and x < 40:
        conc = "Conceito F"
        return conc
    if x >= 40 and x < 60:
        conc = "Conceito E"
        return conc
    if x >= 60 and x < 70:
        conc = "Conceito D"
        return conc
    if x >= 70 and x < 80:
        conc = "Conceito C"
        return conc
    if x >= 80 and x < 90:
        conc = "Conceito B"
        return conc
    if x >= 90 and x <= 100:
        conc = "Conceito A"
        return conc
    
for i in range(90):
    matricula = int(input("Digite a matrícula: "))
    nota1 = float(input("Digite a primeira nota: "))
    nota2 = float(input("Digite a segunda nota: "))
    nota3 = float(input("Digite a terceira nota: "))
    nota4 = float(input("Digite a quarta nota nota: "))
    nota_prova = float(input("Digite a nota da prova final: "))
    resultado = nota_final(nota1,nota2,nota3,nota4) + nota_prova
    conce = conceito(resultado)
    print(f"Matrícula: {matricula}\nNota final: {resultado}\nConceito: {conce}")
    
        
    
    
        