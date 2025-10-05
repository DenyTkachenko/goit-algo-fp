import uuid
from typing import List, Optional, Any

import networkx as nx
import matplotlib.pyplot as plt


class Node:
    def __init__(self, key: Any, color: str = "skyblue"):
        self.left: Optional["Node"] = None
        self.right: Optional["Node"] = None
        self.val: Any = key
        self.color: str = color
        self.id: str = str(uuid.uuid4())


def add_edges(graph: nx.DiGraph, node: Optional[Node], pos: dict, x: float = 0.0, y: float = 0.0, layer: int = 1):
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

# Функція візуалізації купи
def draw_tree(tree_root: Node):
    tree = nx.DiGraph()
    pos = {tree_root.id: (0, 0)}
    tree = add_edges(tree, tree_root, pos)

    colors = [node[1]['color'] for node in tree.nodes(data=True)]
    labels = {node[0]: node[1]['label'] for node in tree.nodes(data=True)}

    plt.figure(figsize=(8, 5))
    nx.draw(tree, pos=pos, labels=labels, arrows=False, node_size=2500, node_color=colors)
    plt.show()


def heap_to_tree(heap: List[Any]) -> Optional[Node]:
    """Створює бінарне дерево (структура Node) з масиву-купі (0-індексація)."""
    if not heap:
        return None

    nodes = [Node(v) for v in heap]
    n = len(nodes)

    for i in range(n):
        li = 2 * i + 1
        ri = 2 * i + 2
        if li < n:
            nodes[i].left = nodes[li]
        if ri < n:
            nodes[i].right = nodes[ri]

    return nodes[0]


def visualize_heap(heap: List[Any]) -> None:
    """Візуалізує бінарну купу (min або max) як дерево."""
    root = heap_to_tree(heap)
    if root is None:
        return
    draw_tree(root)

# Приклад використання
if __name__ == "__main__":
    example_heap = [5, 4, 10, 0, 1, 3]
    visualize_heap(example_heap)