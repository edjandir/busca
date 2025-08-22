def busca_em_profundidade(grafo, estado_inicial, estado_objetivo):
    pilha = [[estado_inicial]]
    visitados = set([estado_inicial])

    while pilha:
        caminho = pilha.pop()
        estado_atual = caminho[-1]

        if estado_atual == estado_objetivo:
            return caminho

        for vizinho in grafo.get(estado_atual, []):
            if vizinho not in visitados:
                visitados.add(vizinho)
                nova_rota = list(caminho)
                nova_rota.append(vizinho)
                pilha.append(nova_rota)
    return None
