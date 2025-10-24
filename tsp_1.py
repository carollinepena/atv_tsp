import random

cidades = [
    "New York", "Los Angeles", "Chicago", "Minneapolis", "Denver", "Dallas",
    "Seattle", "Boston", "San Francisco", "St. Louis", "Houston", "Phoenix", "Salt Lake City"
]

print("Cidades que farão parte do trajeto:")
cidades_com_indices = [f"{i} - {nome}" for i, nome in enumerate(cidades)]
print(", ".join(cidades_com_indices))
print()

dist = [

    [0, 2451, 713, 1018, 1631, 1374, 2408, 213, 2571, 875, 1420, 2145, 1972],
    [2451, 0, 1745, 1524, 831, 1240, 959, 2596, 403, 1589, 1374, 357, 579],
    [713, 1745, 0, 355, 920, 803, 1737, 851, 1858, 262, 940, 1453, 1260],
    [1018, 1524, 355, 0, 700, 862, 1395, 1123, 1584, 466, 1056, 1280, 987],
    [1631, 831, 920, 700, 0, 663, 1021, 1769, 949, 796, 879, 586, 371],
    [1374, 1240, 803, 862, 663, 0, 1681, 1551, 1765, 547, 225, 887, 999],
    [2408, 959, 1737, 1395, 1021, 1681, 0, 2493, 678, 1724, 1891, 1114, 701],
    [213, 2596, 851, 1123, 1769, 1551, 2493, 0, 2699, 1038, 1605, 2300, 2099],
    [2571, 403, 1858, 1584, 949, 1765, 678, 2699, 0, 1744, 1645, 653, 600],
    [875, 1589, 262, 466, 796, 547, 1724, 1038, 1744, 0, 679, 1272, 1162],
    [1420, 1374, 940, 1056, 879, 225, 1891, 1605, 1645, 679, 0, 1017, 1200],
    [2145, 357, 1453, 1280, 586, 887, 1114, 2300, 653, 1272, 1017, 0, 504],
    [1972, 579, 1260, 987, 371, 999, 701, 2099, 600, 1162, 1200, 504, 0]
]


indices = list(range(1, len(dist)))
random.shuffle(indices)
rota = [0] + indices

def mostrar_matriz(matriz, nomes):
    print("\nMatriz de distâncias (km):")
    print("     ", end="")
    for i in range(len(nomes)):
        print(f"{i:5}", end="")
    print()
    for i, linha in enumerate(matriz):
        print(f"{i:2} |", end="")
        for v in linha:
            print(f"{v:5}", end="")
        print()
    print()

mostrar_matriz(dist, cidades)
print("Rota teste:", rota + [rota[0]])

def rota_eh_valida(rota, n):
    return sorted(rota) == list(range(n))


def distancia_rota(rota, matriz):
    total = 0
    for i in range(len(rota) - 1):
        total += matriz[rota[i]][rota[i + 1]]
    total += matriz[rota[-1]][rota[0]]  # volta à cidade inicial
    return total


def descrever_rota(rota, nomes, matriz):
    print("\nPercurso detalhado:\n")
    for i in range(len(rota)):
        atual = rota[i]
        prox = rota[i + 1] if i < len(rota) - 1 else rota[0]
        d = matriz[atual][prox]
        print(f"{nomes[atual]}  →  {nomes[prox]}: {d} km")


def rota_texto(rota, nomes):
    caminho = " -> ".join(nomes[i] for i in rota)
    return caminho + f" -> {nomes[rota[0]]}"


if rota_eh_valida(rota, len(dist)):
    total = distancia_rota(rota, dist)
    print("\n Rota válida!")
    print(f"Distância total: {total} km")
    print("Percurso resumido:")
    print(rota_texto(rota, cidades))
    descrever_rota(rota, cidades, dist)
else:
    print("\nRota inválida.")
