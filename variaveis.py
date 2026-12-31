produto = input("produto: ")
preço = float(input("Preço: "))
quantidade = int(input("Quantidades: "))
total = preço * quantidade
print(f"{produto}: R${total:.2f}")