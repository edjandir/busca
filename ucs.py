import heapq

def busca_custo_uniforme(grafo, estado_inicial, estado_objetivo):
    # Fila de prioridade para os caminhos (custo acumulado, caminho)
    fila_prioridade = []
    heapq.heappush(fila_prioridade, (0, [estado_inicial]))
    visitados = {}

    while fila_prioridade:
        custo_atual, caminho = heapq.heappop(fila_prioridade)
        estado_atual = caminho[-1]

        # Se o estado atual é o objetivo, retorna o caminho e o custo
        if estado_atual == estado_objetivo:
            return caminho, custo_atual

        # Se já visitamos esse estado com custo menor, ignorar
        if estado_atual in visitados and visitados[estado_atual] <= custo_atual:
            continue

        visitados[estado_atual] = custo_atual

        for vizinho, custo_aresta in grafo.get(estado_atual, {}).items():
            custo_total = custo_atual + custo_aresta
            novo_caminho = list(caminho)
            novo_caminho.append(vizinho)
            heapq.heappush(fila_prioridade, (custo_total, novo_caminho))

    return None, float('inf')  # Caso não encontre caminho