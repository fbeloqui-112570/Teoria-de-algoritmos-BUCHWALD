def vertex_cover(grafo):
    aristas = obtener_aristas(grafo)
    vertices = grafo.obtener_vertices()
    return vertex_cover_rec(grafo, vertices, aristas, 0, [], vertices)


def es_vertex_cover(grafo, solucion_parcial, aristas):
    for v, w in aristas:
        if (v, w) not in solucion_parcial and (w, v) not in solucion_parcial:
            return False
    return True


def obtener_aristas(grafo):
    aristas = set()
    for v in grafo.obtener_vertices():
        for w in grafo.adyacentes(v):
            if (v, w) not in aristas and (w, v) not in aristas:
                aristas.add((v, w))
    return aristas


def vertex_cover_rec(
    grafo, vertices, aristas, indice, solucion_parcial, solucion_optima
):
    if len(solucion_parcial) >= len(solucion_optima):
        return solucion_optima
    if indice == len(vertices):
        if es_vertex_cover(grafo, solucion_parcial, aristas):
            return solucion_parcial[:]
        return solucion_optima
    actual = vertices[indice]
    solucion_parcial.append(actual)
    solucion_optima = vertex_cover_rec(
        grafo, vertices, aristas, indice + 1, solucion_parcial, solucion_optima
    )
    solucion_parcial.pop()
    solucion_optima = vertex_cover_rec(
        grafo, vertices, aristas, indice + 1, solucion_parcial, solucion_optima
    )
    return solucion_optima
