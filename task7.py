from __future__ import annotations
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

# Параметри симуляції
N_ROLLS = 50_000_000          # кількість кидків (велика вибірка для точності)
SEED = 42                  # фіксований seed для відтворюваності
CHART_PATH = Path("dice_probabilities.png")
README_PATH = Path("readme.md")

# Аналітичні ймовірності
SUMS = np.arange(2, 13)
ANALYTICAL_COUNTS = np.array([1,2,3,4,5,6,5,4,3,2,1], dtype=float)
ANALYTICAL_PROB = ANALYTICAL_COUNTS / 36.0  # теорія

# Симуляція Монте-Карло
def simulate_two_dice(n_rolls: int, seed: int = 42):
    rng = np.random.default_rng(seed)
    d1 = rng.integers(1, 7, size=n_rolls)
    d2 = rng.integers(1, 7, size=n_rolls)
    sums = d1 + d2
    counts = np.bincount(sums, minlength=13)[2:13]  # індекси 2..12
    prob_mc = counts / n_rolls
    return counts, prob_mc

# Друк таблиці в консоль
def print_table(counts_mc: np.ndarray, prob_mc: np.ndarray, prob_an: np.ndarray):
    header = f"{'Сума':>4} | {'К-ть (MC)':>10} | {'Ймовірн. MC %':>13} | {'Аналіт. %':>10} | {'Абс. помилка %':>14}"
    print(header)
    print("-" * len(header))
    for s, c, pmc, pan in zip(SUMS, counts_mc, prob_mc, prob_an):
        print(f"{s:>4} | {c:>10} | {pmc*100:>13.2f} | {pan*100:>10.2f} | {abs(pmc-pan)*100:>14.3f}")
    max_abs_err = np.max(np.abs(prob_mc - prob_an)) * 100
    mean_abs_err = np.mean(np.abs(prob_mc - prob_an)) * 100
    print("-" * len(header))
    print(f"Макс. абсолютна похибка: {max_abs_err:.3f}%")
    print(f"Середня абсолютна похибка: {mean_abs_err:.3f}%")

# Графік (MC vs Аналітичні)
def show_chart(prob_mc: np.ndarray, prob_an: np.ndarray):
    plt.figure(figsize=(8,5))
    bar_w = 0.4
    plt.bar(SUMS - bar_w/2, prob_mc * 100, width=bar_w, label="Monte Carlo (%)")
    plt.bar(SUMS + bar_w/2, prob_an * 100, width=bar_w, label="Аналітичні (%)")
    plt.title("Ймовірності сум для двох кубиків (Monte Carlo vs Аналітичні)")
    plt.xlabel("Сума")
    plt.ylabel("Ймовірність (%)")
    plt.xticks(SUMS)
    plt.legend()
    plt.tight_layout()
    plt.show()


# Приклад використання
if __name__ == "__main__":
    counts_mc, prob_mc = simulate_two_dice(N_ROLLS, SEED)
    print_table(counts_mc, prob_mc, ANALYTICAL_PROB)
    show_chart(prob_mc, ANALYTICAL_PROB)
