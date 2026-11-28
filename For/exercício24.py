# ============================================
# Exercícios FOR
# Exercício 24 - Tabuada de 1 a 10
# ============================================

# O primeiro for escolhe a tabuada (de 1 até 10)
for numero in range(1, 11):
    print(f"Tabuada do {numero}")

    # O segundo for multiplica de 0 até 10
    for i in range(0, 11):
        print(f"{numero} x {i} = {numero * i}")

    
    print()
