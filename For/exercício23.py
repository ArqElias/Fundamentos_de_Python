# ============================================
# Exercícios FOR
# Exercício 23 - Tabuada de um Número
# ============================================

numero = int(input("Digite um número para ver a tabuada: "))

# range(0, 11) vai de 0 até 10
for i in range(0, 11):
    print(f"{numero} x {i} = {numero * i}")
