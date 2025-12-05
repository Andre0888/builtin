produtos = [
    ("Camiseta", 29.90, 50),
    ("Calça Jeans", 89.90, 25),
    ("Tênis", 129.90, 30),
    ("Meias", 9.90, 100),
    ("Boné", 39.90, 20)
]

print("Inventário da Loja:")
for indice, (nome, preco, quantidade) in enumerate(produtos):
    print(f"{indice}: Produto: {nome}, Preço: {preco:.2f}, Quantidade: {quantidade}")

valor_total_inventario = 0
for nome, preco, quantidade in produtos:
    valor_total_produto = preco * quantidade
    valor_total_inventario += valor_total_produto
print(f"Valor total do inventário: R$ {valor_total_inventario:.2f}")