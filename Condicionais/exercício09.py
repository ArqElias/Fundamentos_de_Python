# ============================================
# Exercícios Condicionais
# Exercício 09 - Reajuste Salarial
# ============================================

salario = float(input("Digite o salário do funcionário: "))

# Aumento de 30% somente para salário abaixo de 500 reais
if salario < 500:
    novo_salario = salario + salario * 0.30
    print("Salário reajustado:", novo_salario)
else:
    print("O funcionário não tem direito a aumento.")
