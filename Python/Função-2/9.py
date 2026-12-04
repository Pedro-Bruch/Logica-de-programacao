def imc(x, y):
    imc = x / (y*y)
    if imc < 20:
        print(f"Magro. IMC: {imc}.")
    elif imc >= 20 and imc <= 24:
        print(f"Normal. IMC: {imc}.")
    elif imc >= 25 and imc <= 29:
        print(f"Acima do peso. IMC: {imc}.")
    elif imc >= 30 and imc <= 34:
        print(f"Obeso. IMC: {imc}.")
    elif imc > 34:
        print(f"Muito obeso. IMC: {imc}.")
    
peso = float(input("Digite o seu peso corporal (em kg): "))
altura = float(input("Digite a sua altura (em metros): "))
imc(peso, altura)
        