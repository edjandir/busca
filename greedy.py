import heapq

def busca_gulosa( grafo, heuristicas, estado_inicial, estado_objetivo):
    fila_prioridade = []
    heapq.heappush(fila_prioridade, (heuristicas[estado_objetivo].get(estado_inicial, float('inf')), [estado_inicial]))
    visitados = set()

    while fila_prioridade:
        _, caminho = heapq.heappop(fila_prioridade)
        estado_atual = caminho[-1]

        if estado_atual == estado_objetivo:
            # Calcular o custo total da heurística no caminho encontrado
            custo_total_heuristica = sum(heuristicas[estado_objetivo].get(n, 0) for n in caminho)
            return caminho, custo_total_heuristica

        if estado_atual in visitados:
            continue

        visitados.add(estado_atual)

        for vizinho in grafo.get(estado_atual, []):
            if vizinho not in visitados:
                custo_h = heuristicas[estado_objetivo].get(vizinho, float('inf'))
                novo_caminho = list(caminho)
                novo_caminho.append(vizinho)
                heapq.heappush(fila_prioridade, (custo_h, novo_caminho))

    return None, float('inf')
