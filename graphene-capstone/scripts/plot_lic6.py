import re

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from calculate_tc import RESULTS
from prepare_lic6 import BASE


def fermi(output):
    log = output.read_text(encoding="utf-8", errors="replace")
    if "JOB DONE" not in log:
        raise ValueError(f"Calculation incomplete: {output}")
    matches = re.findall(r"the Fermi energy is\s+([-+\d.]+)", log)
    if not matches:
        raise ValueError(f"No Fermi energy: {output}")
    return float(matches[-1])


def main():
    fig, axes = plt.subplots(2, 2, figsize=(9, 7), sharey=True,
                            gridspec_kw={"width_ratios": [3, 1]}, layout="constrained")
    for row, system in enumerate(("bulk-lic6", "mono-lic6")):
        folder = BASE / system
        scf_ef = fermi(folder / "scf.out")
        nscf_ef = fermi(folder / "nscf.out")
        bands = np.loadtxt(folder / "lic6.bands.gnu")
        dos = np.loadtxt(folder / "lic6.dos")
        stops = np.r_[0, np.where(np.diff(bands[:, 0]) < 0)[0] + 1, len(bands)]
        ax, ax_dos = axes[row]
        for start, stop in zip(stops, stops[1:]):
            ax.plot(bands[start:stop, 0], bands[start:stop, 1] - scf_ef, color="#334b78", lw=0.8)
        path = bands[:stops[1], 0]
        ax.set(xticks=path[[0, 40, 80, 120]], xticklabels=["Γ", "M", "K", "Γ"],
               title=f"{system}  |  SCF EF = {scf_ef:.3f} eV", ylabel="E − EF (eV)", ylim=(-5, 5))
        ax.grid(axis="x", alpha=.3)
        ax_dos.plot(dos[:, 1], dos[:, 0] - nscf_ef, color="#007e78")
        ax_dos.set(xlabel="states / eV / cell", title=f"NSCF EF = {nscf_ef:.3f} eV")
        for panel in (ax, ax_dos):
            panel.axhline(0, color="0.4", linestyle="--", linewidth=.8)
    RESULTS.mkdir(parents=True, exist_ok=True)
    fig.savefig(RESULTS / "lic6-band-dos.png", dpi=180)


if __name__ == "__main__":
    main()

