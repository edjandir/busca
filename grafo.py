# grafo.py

# Grafo simples (não ponderado)
grafo = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': [],
    'E': ['F'],
    'F': []
}

# Grafo ponderado, com custos nas arestas
grafo_ponderado = {
    'A': {'B': 2, 'C': 4},
    'B': {'D': 1, 'E': 7},
    'C': {'F': 3},
    'D': {},
    'E': {'F': 1},
    'F': {}
}

# Heurística que dá a estimativa da distância de cada nó para vários possíveis objetivos
heuristicas = {
    'F': {
        'A': 5,
        'B': 3,
        'C': 2,
        'D': 6,
        'E': 1,
        'F': 0
    },
    'E': {
        'A': 6,
        'B': 2,
        'C': 4,
        'D': 5,
        'E': 0,
        'F': 1
    },
    #  incluir para outros objetivos conforme necessário
}