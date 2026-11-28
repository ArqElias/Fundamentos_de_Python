# ============================================
# Exercícios FOR
# Exercício 21 - Soma de 15 Números
# ============================================

# A soma começa em zero
soma = 0

# range(1, 16) repete 15 vezes (de 1 até 15)
for x in range(1, 16):
    numero = int(input(f"Digite o {x}º número inteiro: "))
    soma = soma + numero

print(f"A soma dos 15 números é: {soma}")
