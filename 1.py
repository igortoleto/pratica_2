valor_reais = 100.00
taxa_dolar = 5.20
taxa_euro = 6.15

valor_dolar = valor_reais / taxa_dolar
valor_euro = valor_reais / taxa_euro

print("=== Conversor de Moedas ===")
print(f"Valor em reais: R$ {valor_reais:.2f}")
print(f"Equivalente em dólares: US$ {valor_dolar:.2f}")
print(f"Equivalente em euros: € {valor_euro:.2f}")
