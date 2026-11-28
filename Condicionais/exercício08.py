# ============================================
# Exercícios Condicionais
# Exercício 08 - Salário do Funcionário
# ============================================

nome = input("Digite o nome do funcionário: ")
cargo = input("Digite o cargo do funcionário: ")
salario = float(input("Digite o salário do funcionário: "))

# Se ganhar abaixo de 1000 reais, recebe mais 10%
if salario < 1000:
    salario = salario + salario * 0.10

print("Nome:", nome)
print("Cargo:", cargo)
print("Salário:", salario)
