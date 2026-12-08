# n1 = float(input("digite nume:"))
# n2 = float(input("digite nume:"))





# def soma (n1, n2):
#     resultado = n1 + n2
#     return resultado



# def mutiplicaçao (n1, n2):
#     resultado = n1 * n2
#     return resultado



# def subitraçao (n1, n2):
#     resultado = n1 - n2
#     return resultado


# def divisao (n1, n2):
#     resultado = n1 / n2
#     return resultado

# print (soma(n1,n1))
# print (subitraçao(n1,n2))
# print (mutiplicaçao(n1,n2))
# print (divisao(n1,n2))
peso = float(input("Digite seu peso: "))
altura = float(input("Digite sua altura: "))

def calculadora_imc(peso, altura):
    imc = peso / (altura ** 2)
    return imc

imc = calculadora_imc(peso, altura)

if imc <= 18.5:
    print("Estado de magreza")
elif 18.5 <= imc <= 24.9:
    print("Peso adequado")
elif 25 <= imc <= 29.9:
    print("Sobrepeso")
elif 30 <= imc <= 39.9:
    print("Obesidade")
else:
    print("Obesidade grave")
calculadora_imc(peso,altura)