print("DESCONTO DE 25%")
preco = float(input("Digite o preço do produto: R$ "))

desconto = preco * 0.25
novo_preco = preco - desconto

print(f"Preço original: R$ {preco:.2f}")
print(f"Desconto de 25%: R$ {desconto:.2f}")
print(f"Novo preço: R$ {novo_preco:.2f}")

print()

