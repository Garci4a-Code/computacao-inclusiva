# Sua sintaxe se baseia em: nome_da_variavel = {"chave": "valor"}
# É mutável e ordenada, onde sua identificação dentro do dicionário é a chave
carros = {"marca": "Volkswagen", "modelo": "Polo GTS", "ano": 2020}
print(carros["marca"])
print("=" * 10)
print(carros["modelo"])
print("=" * 10)
print(carros["ano"])
print("=" * 20)
celular = {"marca": "iPhone", "modelo": "16 Pro Max", "valor": 12000}
print(f"\nA marca do celular é {celular["marca"]}\nSeu modelo é {celular["modelo"]}\nSeu valor é R${celular["valor"]}")
print("=" * 10)
for chave in celular:
    print(chave)
print("=" * 5)
for valor in celular.values():
    print(valor)