from __future__ import annotations
import math
from typing import List, Tuple

import matplotlib.pyplot as plt
from matplotlib.collections import PolyCollection

Vec = Tuple[float, float]

def rotate(vec: Vec, angle: float) -> Vec:
    x, y = vec
    ca, sa = math.cos(angle), math.sin(angle)
    return (x * ca - y * sa, x * sa + y * ca)

def add(a: Vec, b: Vec) -> Vec:
    return (a[0] + b[0], a[1] + b[1])

def square_corners(x: float, y: float, size: float, angle: float) -> List[Vec]:
    u = rotate((size, 0.0), angle) # вздовж нижнього ребра
    v = rotate((0.0, size), angle) # перпендикуляр вгору
    bl: Vec = (x, y)
    br: Vec = add(bl, u)
    tl: Vec = add(bl, v)
    tr: Vec = add(br, v)
    return [bl, br, tr, tl]

def collect_tree(polys: List[List[Vec]], x: float, y: float, size: float, angle: float, depth: int) -> int:
    # Рекурсивно збирає вершини квадратів у список polys і повертає їх кількість.
    corners = square_corners(x, y, size, angle)
    polys.append(corners)
    if depth == 0:
        return 1

    s_child = size / math.sqrt(2.0)
    angle_left = angle + math.pi / 4.0
    angle_right = angle - math.pi / 4.0

    tl = corners[3] # верхній лівий кут поточного квадрата
    u_left = rotate((s_child, 0.0), angle_left)

    cnt = 1
    cnt += collect_tree(polys, tl[0], tl[1], s_child, angle_left, depth - 1) # лівий
    bl_right = add(tl, u_left)
    cnt += collect_tree(polys, bl_right[0], bl_right[1], s_child, angle_right, depth - 1) # правий
    return cnt

if __name__ == "__main__":
    try:
        level = int(input("Вкажіть рівень рекурсії (рекомендовано 10–14): ").strip())
    except Exception:
        level = 12

    if level < 0:
        level = 0

    print(f"[LOG] Починаю будувати дерево Піфагора. Рівень: {level}")
    plt.ioff() # вимикаємо інтерактивне оновлення — так швидше

    fig, ax = plt.subplots(figsize=(8, 8), dpi=100)

    print("[LOG] Генерую вершини квадратів рекурсивно...")
    polys: List[List[Vec]] = []
    total = collect_tree(polys, x=0.0, y=0.0, size=1.0, angle=0.0, depth=level)
    print(f"[LOG] Згенеровано квадратів: {total}. Створюю колекцію для швидкого відмалювання...")

    # Малюю через колекції для оптимізації
    collection = PolyCollection(polys, antialiased=False, linewidths=0.0)
    ax.add_collection(collection)

    ax.set_aspect('equal', adjustable='box')
    ax.axis('off')
    ax.autoscale()

    print("[LOG] Рендеринг фрактала...")
    fig.canvas.draw()
    print("[LOG] Готово. Відкриваю вікно відображення.")
    plt.show()
