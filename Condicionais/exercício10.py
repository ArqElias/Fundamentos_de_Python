# ============================================
# Exercícios Condicionais
# Exercício 10 - Preço de Venda de Produtos
# ============================================

preco_compra = float(input("Digite o preço de compra do produto: "))
percentual = float(input("Digite o percentual a ser aplicado (ex: 50): "))

preco_venda = preco_compra + preco_compra * percentual / 100

print("Preço de venda:", preco_venda)

# Avisa se o percentual for menor que 50
if percentual < 50:
    print("Atenção: o produto será vendido com uma margem muito pequena de lucro.")
