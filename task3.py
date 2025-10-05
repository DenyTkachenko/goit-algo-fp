from __future__ import annotations
from typing import Dict, List, Tuple, Hashable
import heapq
import math

# Тип графа: список суміжності
Graph = Dict[Hashable, List[Tuple[Hashable, float]]]

def add_edge(g: Graph, u: Hashable, v: Hashable, w: float, undirected: bool = True) -> None:
    """
    Додає ребро u -> v з вагою w. Якщо undirected=True, додає також v -> u.
    """
    if u not in g:
        g[u] = []
    if v not in g:
        g[v] = []
    g[u].append((v, w))
    if undirected:
        g[v].append((u, w))

def dijkstra(g: Graph, start: Hashable) -> Dict[Hashable, float]:
    """
    Алгоритм Дейкстри з використанням бінарної купи (heapq).
    Повертає словник найкоротших відстаней від start до кожної вершини.
    """
    dist: Dict[Hashable, float] = {v: math.inf for v in g.keys()}
    if start not in g:
        g[start] = []  # гарантуємо наявність стартової вершини у графі
    dist[start] = 0.0

    # Бінарна купа - піраміда: (поточна_відстань, вершина)
    heap: List[Tuple[float, Hashable]] = [(0.0, start)]

    while heap:
        d, u = heapq.heappop(heap)
        # Якщо у купі застаріла відстань — пропускаємо
        if d != dist[u]:
            continue
        # Релаксації ребер
        for v, w in g[u]:
            nd = d + w
            if nd < dist[v]:
                dist[v] = nd
                heapq.heappush(heap, (nd, v))

    return dist


# Приклад використання
if __name__ == "__main__":
    g: Graph = {}

    # Приклад неорієнтованого зваженого графа
    add_edge(g, "A", "B", 4)
    add_edge(g, "A", "C", 2)
    add_edge(g, "B", "C", 1)
    add_edge(g, "B", "D", 5)
    add_edge(g, "C", "D", 8)
    add_edge(g, "C", "E", 10)
    add_edge(g, "D", "E", 2)
    add_edge(g, "D", "Z", 6)
    add_edge(g, "E", "Z", 3)

    start = "A"
    distances = dijkstra(g, start)

    # Вивід найкоротших відстаней від A до всіх вершин
    for node in sorted(distances.keys(), key=str):
        print(f"{start} -> {node}: {distances[node]}")
