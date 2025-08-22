from collections import deque

def busca_em_largura(grafo, estado_inicial, estado_objetivo):
    fila = deque([[estado_inicial]])
    visitados = set([estado_inicial])

    while fila:
        caminho = fila.popleft()
        estado_atual = caminho[-1]

        if estado_atual == estado_objetivo:
            return caminho

        for vizinho in grafo.get(estado_atual, []):
            if vizinho not in visitados:
                visitados.add(vizinho)
                nova_rota = list(caminho)
                nova_rota.append(vizinho)
                fila.append(nova_rota)
    return None
