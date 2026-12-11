import csv
import math
from pathlib import Path

RESULTS = Path(__file__).resolve().parents[1] / "results" / "superconductivity"
CM_TO_K = 1.438776877
MU_STAR = 0.115
MATERIALS = [
    ("Bulk CaC6", 0.68, 284.3, 11.5),
    ("Mono CaC6", 0.40, 309.9, 1.4),
    ("Bulk LiC6", 0.33, 715.7, 0.9),
    ("Mono LiC6", 0.61, 277.8, 8.1),
]


def calculate_tc(lam, omega_cm, mu=MU_STAR):
    if not all(map(math.isfinite, (lam, omega_cm, mu))) or lam <= 0 or omega_cm <= 0 or mu < 0:
        raise ValueError("Invalid physical parameters")
    denominator = lam - mu * (1 + 0.62 * lam)
    if denominator <= 0:
        raise ValueError("Formula outside valid domain")
    return omega_cm * CM_TO_K / 1.2 * math.exp(-1.04 * (1 + lam) / denominator)


def main():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    RESULTS.mkdir(parents=True, exist_ok=True)
    with (RESULTS / "tc-comparison.csv").open("w", newline="", encoding="utf-8") as stream:
        writer = csv.writer(stream)
        writer.writerow(["material", "lambda", "omega_log_cm-1", "mu_star", "paper_K", "calculated_K", "difference_K"])
        calculated = []
        for name, lam, omega, paper in MATERIALS:
            value = calculate_tc(lam, omega)
            calculated.append(value)
            writer.writerow([name, lam, omega, MU_STAR, paper, f"{value:.6f}", f"{value-paper:+.6f}"])
            print(f"{name:10} paper={paper:5.2f} K, calculated={value:5.2f} K")

    fig, ax = plt.subplots(figsize=(8, 4.5), layout="constrained")
    x = range(len(MATERIALS))
    for offset, values, label, color in [
        (-0.19, [row[3] for row in MATERIALS], "Paper, Table 1", "#334b78"),
        (0.19, calculated, "Python, simplified Allen–Dynes", "#007e78"),
    ]:
        bars = ax.bar([i + offset for i in x], values, 0.36, label=label, color=color)
        ax.bar_label(bars, fmt="%.2f", padding=3)
    ax.set(xticks=list(x), xticklabels=[row[0] for row in MATERIALS], ylabel="Critical temperature (K)", ylim=(0, 14))
    ax.legend(frameon=False)
    fig.savefig(RESULTS / "tc-comparison.png", dpi=180)
    plt.close(fig)

    x = [0.2 + i * 0.01 for i in range(131)]
    fig, ax = plt.subplots(figsize=(8, 4.5), layout="constrained")
    curves = [(277.8, .115), (220, .115), (350, .115), (277.8, .10), (277.8, .13)]
    with (RESULTS / "tc-sensitivity.csv").open("w", newline="", encoding="utf-8") as stream:
        writer = csv.writer(stream)
        writer.writerow(["lambda", "omega_log_cm-1", "mu_star", "calculated_K"])
        for omega, mu in curves:
            values = [calculate_tc(lam, omega, mu) for lam in x]
            ax.plot(x, values, label=f"{omega:g} cm⁻¹, μ*={mu:g}")
            writer.writerows((f"{lam:.2f}", omega, mu, f"{value:.8f}") for lam, value in zip(x, values))
    ax.set(xlabel="Electron–phonon coupling λ", ylabel="Critical temperature (K)", title="Allen–Dynes parameter sensitivity")
    ax.legend(frameon=False)
    fig.savefig(RESULTS / "tc-sensitivity.png", dpi=180)
    plt.close(fig)
    print("Sensitivity at lambda=1:", calculate_tc(1, 277.8))


if __name__ == "__main__":
    main()

