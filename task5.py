
from __future__ import annotations
import uuid
from typing import Optional, Any, Dict, List, Tuple
from collections import deque

import networkx as nx
import matplotlib.pyplot as plt

class Node:
    def __init__(self, key: Any, color: str = "#B0B0B0"):
        self.left: Optional["Node"] = None
        self.right: Optional["Node"] = None
        self.val: Any = key
        self.color: str = color
        self.id: str = str(uuid.uuid4())


def add_edges(graph: nx.DiGraph, node: Optional[Node], pos: Dict[str, Tuple[float, float]], x: float = 0.0, y: float = 0.0, layer: int = 1):
    if node is not None:
        graph.add_node(node.id, color=node.color, label=node.val)

        if node.left:
            graph.add_edge(node.id, node.left.id)
            l = x - 1 / (2 ** layer)
            pos[node.left.id] = (l, y - 1)
            add_edges(graph, node.left, pos, x=l, y=y - 1, layer=layer + 1)

        if node.right:
            graph.add_edge(node.id, node.right.id)
            r = x + 1 / (2 ** layer)
            pos[node.right.id] = (r, y - 1)
            add_edges(graph, node.right, pos, x=r, y=y - 1, layer=layer + 1)

    return graph



# Допоміжні функції для малювання
def _hex_clamp(v: int) -> int:
    return max(0, min(255, v))

def _to_hex(rgb: Tuple[int, int, int]) -> str:
    return "#{:02X}{:02X}{:02X}".format(_hex_clamp(rgb[0]), _hex_clamp(rgb[1]), _hex_clamp(rgb[2]))

def _parse_hex(color: str) -> Tuple[int, int, int]:
    color = color.lstrip("#")
    return int(color[0:2], 16), int(color[2:4], 16), int(color[4:6], 16)

def gradient_colors(n: int, base_color: str = "#1296F0") -> List[str]:
    """Повертає n відтінків від більш темного до світлого на основі base_color."""
    if n <= 0:
        return []
    base = _parse_hex(base_color)
    white = (255, 255, 255)
    if n == 1:
        t_values = [0.6]
    else:
        # Починаємо з темнішого (t_start) і рухаємось до світлого (t_end)
        t_start, t_end = 0.15, 0.9
        t_values = [t_start + (t_end - t_start) * i / (n - 1) for i in range(n)]

    colors = []
    for t in t_values:
        # Лінійна інтерполяція до білого
        r = int(base[0] * (1 - t) + white[0] * t)
        g = int(base[1] * (1 - t) + white[1] * t)
        b = int(base[2] * (1 - t) + white[2] * t)
        colors.append(_to_hex((r, g, b)))
    return colors

def redraw(ax, tree: nx.DiGraph, pos: Dict[str, Tuple[float, float]]):
    ax.clear()
    labels = {n: tree.nodes[n]["label"] for n in tree.nodes()}
    colors = [tree.nodes[n]["color"] for n in tree.nodes()]
    nx.draw(tree, pos=pos, labels=labels, arrows=False, node_size=2500, node_color=colors, ax=ax)
    ax.set_axis_off()
    plt.pause(0.5)  # пауза між кроками


# Обхід (стек/черга)
def animate_bfs(root: Node, base_color: str = "#1296F0"):
    # Побудова графа та початкових позицій
    tree = nx.DiGraph()
    pos = {root.id: (0, 0)}
    add_edges(tree, root, pos)

    # Підрахунок вузлів для генерації кількості кольорів (BFS чергою)
    order_nodes: List[Node] = []
    visited = set()
    q = deque([root])
    while q:
        cur = q.popleft()
        if cur.id in visited:
            continue
        visited.add(cur.id)
        order_nodes.append(cur)
        if cur.left:
            q.append(cur.left)
        if cur.right:
            q.append(cur.right)

    palette = gradient_colors(len(order_nodes), base_color)

    # Скидаємо всі кольори в сірий, потім фарбуємо за кроками
    for n in tree.nodes():
        tree.nodes[n]["color"] = "#B0B0B0"

    plt.ion()
    fig, ax = plt.subplots(figsize=(8, 5))
    redraw(ax, tree, pos)

    for i, node in enumerate(order_nodes):
        tree.nodes[node.id]["color"] = palette[i]
        redraw(ax, tree, pos)

    plt.ioff()
    plt.show()

def animate_dfs(root: Node, base_color: str = "#1296F0"):
    # Побудова графа та позицій
    tree = nx.DiGraph()
    pos = {root.id: (0, 0)}
    add_edges(tree, root, pos)

    # Ітеративний DFS (префіксний) за допомогою стеку
    order_nodes: List[Node] = []
    visited = set()
    stack: List[Node] = [root]

    while stack:
        cur = stack.pop()
        if cur.id in visited:
            continue
        visited.add(cur.id)
        order_nodes.append(cur)
        # Спочатку додамо праву, потім ліву — щоб ліва відвідалась першою (LIFO)
        if cur.right:
            stack.append(cur.right)
        if cur.left:
            stack.append(cur.left)

    palette = gradient_colors(len(order_nodes), base_color)

    # Скидаємо кольори і анімуємо
    for n in tree.nodes():
        tree.nodes[n]["color"] = "#B0B0B0"

    plt.ion()
    fig, ax = plt.subplots(figsize=(8, 5))
    redraw(ax, tree, pos)

    for i, node in enumerate(order_nodes):
        tree.nodes[node.id]["color"] = palette[i]
        redraw(ax, tree, pos)

    plt.ioff()
    plt.show()


# Приклад використання
if __name__ == "__main__":
    root = Node(0)
    root.left = Node(4)
    root.left.left = Node(5)
    root.left.right = Node(10)
    root.right = Node(1)
    root.right.left = Node(3)

    # Візуалізація BFS (ширина), потім DFS (глибина)
    animate_bfs(root, base_color="#1296F0")
    animate_dfs(root, base_color="#1296F0")
