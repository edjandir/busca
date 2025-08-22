# app.py

import sys
from grafo import grafo, grafo_ponderado, heuristicas
from bfs import busca_em_largura
from dfs import busca_em_profundidade
from ucs import busca_custo_uniforme
from greedy import busca_gulosa
from astar import busca_a_estrela

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Informe o algoritmo desejado: bfs, dfs, ucs, greedy ou astar")
        sys.exit(1)

    algoritmo = sys.argv[1].lower()
    estado_inicial = 'A'
    estado_objetivo = 'F'

    if algoritmo == "bfs":
        caminho = busca_em_largura(grafo, estado_inicial, estado_objetivo)
        print("Caminho (BFS):", caminho)
    elif algoritmo == "dfs":
        caminho = busca_em_profundidade(grafo, estado_inicial, estado_objetivo)
        print("Caminho (DFS):", caminho)
    elif algoritmo == "ucs":
        caminho, custo = busca_custo_uniforme(grafo_ponderado, estado_inicial, estado_objetivo)
        print("Caminho (UCS):", caminho)
        print("Custo Total:", custo)
    elif algoritmo == "greedy":
        caminho = busca_gulosa(grafo, heuristicas, estado_inicial, estado_objetivo)
        print("Caminho (Busca Gulosa):", caminho)
    elif algoritmo == "astar":
        caminho, custo = busca_a_estrela(grafo_ponderado, heuristicas, estado_inicial, estado_objetivo)
        print("Caminho (A*):", caminho)
        print("Custo Total:", custo)
    else:
        print("Algoritmo não reconhecido. Use 'bfs', 'dfs', 'ucs', 'greedy' ou 'astar'.")
