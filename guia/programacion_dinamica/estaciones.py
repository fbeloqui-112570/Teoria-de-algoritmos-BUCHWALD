[20, 3, 12, 4, 8, 21]


def recorrido(estaciones):
    OPT = [0] * len(estaciones)
    OPT[0] = estaciones[0]
    OPT[1] = min(estaciones[0], estaciones[1])
    OPT[2] = min(estaciones[0], estaciones[1], estaciones[2])
    for i in range(3, len(estaciones)):
        OPT[i] = min(OPT[i - 1], OPT[i - 2], OPT[i - 3]) + estaciones[i]
    return OPT


if __name__ == "__main__":
    print(recorrido([20, 3, 12, 4, 8, 21]))
