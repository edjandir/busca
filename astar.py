# astar.py

import heapq

def busca_a_estrela(grafo, heuristicas, estado_inicial, estado_objetivo):
    fila_prioridade = []
    # Cada elemento no heap: (f(n) = g + h, g(n), caminho)
    heapq.heappush(fila_prioridade, (heuristicas[estado_objetivo].get(estado_inicial, float('inf')), 0, [estado_inicial]))
    visitados = {}

    while fila_prioridade:
        f, g, caminho = heapq.heappop(fila_prioridade)
        estado_atual = caminho[-1]

        if estado_atual == estado_objetivo:
            return caminho, g

        if estado_atual in visitados and visitados[estado_atual] <= g:
            continue
        
        visitados[estado_atual] = g

        for vizinho, custo_aresta in grafo.get(estado_atual, {}).items():
            g_vizinho = g + custo_aresta
            h_vizinho = heuristicas[estado_objetivo].get(vizinho, float('inf'))
            f_vizinho = g_vizinho + h_vizinho
            novo_caminho = list(caminho)
            novo_caminho.append(vizinho)
            heapq.heappush(fila_prioridade, (f_vizinho, g_vizinho, novo_caminho))

    return None, float('inf')
