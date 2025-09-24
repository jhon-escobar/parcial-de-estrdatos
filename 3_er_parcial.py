def camino_labertinto(matriz, inicio, fin, visitados=None):
    if visitados is None:
        visitados = set()
    x, y = inicio
    filas, columnas = len(matriz), len(matriz[0])
    if (x, y) == fin:
        return [fin]
    if (x < 0 or x >= filas or y < 0 or y >= columnas or
        matriz[x][y] == 1 or (x, y) in visitados):
        return []
    visitados.add((x, y))
    # Movimientos: derecha, abajo, izquierda, arriba
    for dx, dy in [(0,1), (1,0), (0,-1), (-1,0)]:
        nx, ny = x + dx, y + dy
        camino = camino_labertinto(matriz, (nx, ny), fin, visitados)
        if camino:
            return [(x, y)] + camino
    visitados.remove((x, y))
    return []




