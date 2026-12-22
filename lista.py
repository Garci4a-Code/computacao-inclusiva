# São ordenadas e mutáveis, usando o índice como identificador; sempre começamos a contar a partir do zero.
# Índice     0        1         2          3
frutas = ["banana", "maçã", "laranja", "abacaxi"]
# ==
numeros = [1, 2, 3, 4]
# ==
numeros_f = [1.5, 2.7, 3.6, 4.9]
# ==
lista_com_diferentes_dados = ["laranja", 2, 4.9, "maçã"]
# ==
print(frutas[3])
print("=" * 10)
print(numeros[2])
print("=" * 10)
print(numeros_f[0])
print("=" * 10)
print(lista_com_diferentes_dados[3])
print("=" * 10)
for fruta in frutas:
    print(fruta)