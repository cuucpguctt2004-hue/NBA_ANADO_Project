"""Figures de la fiche intermédiaire (ANDO 2026).
Usage : python make_fiche_figures.py  -> outputs/figures/fig_fiche_*.png
"""
import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

DIR = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(DIR, "outputs", "figures")
os.makedirs(OUT, exist_ok=True)

df = pd.read_csv(os.path.join(DIR, "nba_2023_2024_cleaned.csv"))
ACTIVES = ["3PAr", "TS%", "USG%", "AST%", "TRB%", "BLK%", "STL%", "TOV%"]
POSTES = ["PG", "SG", "SF", "PF", "C"]
COUL = ["#4C72B0", "#DD8452", "#55A868", "#C44E52", "#8172B3"]

plt.rcParams.update({"font.size": 9, "axes.spines.top": False, "axes.spines.right": False})
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 3.9), gridspec_kw={"width_ratios": [1, 1.1]})

# (a) 3PAr par poste
rng = np.random.default_rng(0)
data = [df.loc[df.Pos == p, "3PAr"].values for p in POSTES]
bp = ax1.boxplot(data, patch_artist=True, widths=0.55, showfliers=False,
                 medianprops=dict(color="black"))
for patch, c in zip(bp["boxes"], COUL):
    patch.set_facecolor(c); patch.set_alpha(0.55)
for i, d in enumerate(data, start=1):
    ax1.scatter(i + rng.uniform(-0.18, 0.18, len(d)), d, s=6, color="black", alpha=0.35, lw=0)
ax1.set_xticks(range(1, 6), [f"{p}\n(n={len(d)})" for p, d in zip(POSTES, data)])
ax1.set_ylabel("3PAr  (part des tirs pris à 3 pts)")
ax1.set_title("(a) Fréquence de tir à 3 points selon le poste déclaré", fontsize=9.5)
ax1.grid(axis="y", alpha=0.3)

# (b) corrélations : 8 variables actives + BPM (supplémentaire)
cols = ACTIVES + ["BPM"]
C = df[cols].corr().values
mask = np.triu(np.ones_like(C, dtype=bool))
Cm = np.ma.array(C, mask=mask)
im = ax2.imshow(Cm, cmap="RdBu_r", vmin=-1, vmax=1)
for i in range(len(cols)):
    for j in range(i):
        ax2.text(j, i, f"{C[i, j]:.2f}".replace(".", ","), ha="center", va="center",
                 fontsize=7, color="white" if abs(C[i, j]) > 0.5 else "black")
ax2.set_xticks(range(len(cols)), cols, rotation=45, ha="right")
ax2.set_yticks(range(len(cols)), cols)
for s in ax2.spines.values():
    s.set_visible(False)
ax2.axhline(len(cols) - 1.5, color="grey", lw=0.8, ls="--")
ax2.set_title("(b) Corrélations de Pearson (BPM : variable supplémentaire)", fontsize=9.5)
fig.colorbar(im, ax=ax2, fraction=0.04, pad=0.02)

fig.tight_layout()
fig.savefig(os.path.join(OUT, "fig_fiche_eda.png"), dpi=220, bbox_inches="tight")
print("OK ->", os.path.join(OUT, "fig_fiche_eda.png"))

# Chiffres cités dans la fiche
print(df[cols].describe().T[["mean", "std", "min", "25%", "50%", "max"]].round(3))
print("r(TRB%,3PAr) =", round(df["TRB%"].corr(df["3PAr"]), 2),
      " r(TRB%,BLK%) =", round(df["TRB%"].corr(df["BLK%"]), 2))
print(df.groupby("Pos")["3PAr"].median().reindex(POSTES).round(2))
