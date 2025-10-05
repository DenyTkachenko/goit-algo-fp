from __future__ import annotations
from typing import Dict, List

def greedy_algorithm(items: Dict[str, Dict[str, int]], budget: int) -> List[str]:
    """
    Жадібний алгоритм: сортуємо за співвідношенням калорії/вартість (спадно)
    і додаємо страви, поки вистачає бюджету.
    Повертає список назв страв.
    """
    sorted_items = sorted(
        items.items(),
        key=lambda kv: (kv[1]["calories"] / kv[1]["cost"]),
        reverse=True,
    )
    chosen: List[str] = []
    remaining = budget
    for name, data in sorted_items:
        c = data["cost"]
        if c <= remaining:
            chosen.append(name)
            remaining -= c
    return chosen

def dynamic_programming(items: Dict[str, Dict[str, int]], budget: int) -> List[str]:
    """
    Динамічне програмування: максимізує суму калорій при обмеженні бюджету.
    Повертає оптимальний список назв страв.
    """
    names = list(items.keys())
    costs = [items[n]["cost"] for n in names]
    vals = [items[n]["calories"] for n in names]
    n = len(names)

    # dp[i][w] = макс. калорій, використовуючи перші i предметів та бюджет w
    dp = [[0] * (budget + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        cost_i = costs[i - 1]
        val_i = vals[i - 1]
        for w in range(budget + 1):
            dp[i][w] = dp[i - 1][w]
            if cost_i <= w:
                dp[i][w] = max(dp[i][w], dp[i - 1][w - cost_i] + val_i)

    # Відновлення вибору
    res: List[str] = []
    w = budget
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i - 1][w]:
            res.append(names[i - 1])
            w -= costs[i - 1]
    res.reverse()
    return res

# Приклад використання
if __name__ == "__main__":
    items: Dict[str, Dict[str, int]] = {
    "pizza": {"cost": 50, "calories": 300},
    "hamburger": {"cost": 40, "calories": 250},
    "hot-dog": {"cost": 30, "calories": 200},
    "pepsi": {"cost": 10, "calories": 100},
    "cola": {"cost": 15, "calories": 220},
    "potato": {"cost": 25, "calories": 350},
    }
    budget = 100
    print("Страви з співвідношенням калорій до вартості в рамках бюджету:", greedy_algorithm(items, budget))
    print("Оптимальний набір страв для максимізації калорійності при заданому бюджеті:", dynamic_programming(items, budget))
