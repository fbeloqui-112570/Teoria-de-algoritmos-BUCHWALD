def juan_el_vago(trabajos):
    if len(trabajos) == 0:
        return []
    if len(trabajos) == 1:
        return [0]

    OPT = [0] * len(trabajos)
    OPT[0] = trabajos[0]
    OPT[1] = max(trabajos[0], trabajos[1])

    for i in range(2, len(trabajos)):
        OPT[i] = max(OPT[i - 1], trabajos[i] + OPT[i - 2])

    reconstruccion = []
    i = len(OPT) - 1

    while i > -1:
        if i == 0 or OPT[i] != OPT[i - 1]:
            reconstruccion.append(i)
            i -= 2
        else:
            i -= 1

    reconstruccion.reverse()
    return reconstruccion


def main():
    trabajos = [100, 5, 50, 1, 1, 200]
    print(juan_el_vago(trabajos))


if __name__ == "__main__":
    main()
