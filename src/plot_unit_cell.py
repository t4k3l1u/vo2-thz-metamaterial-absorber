"""Draw the metasurface unit-cell schematic from the design parameters.

This is an original drawing produced from ``data/unit_cell_parameters.json``
(top view of the three concentric VO2 rings + side view of the layer stack).
It deliberately does not reproduce any figure from the source paper.
"""

from __future__ import annotations

import json
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Annulus

ROOT = Path(__file__).resolve().parents[1]
PARAMS_FILE = ROOT / "data" / "unit_cell_parameters.json"
FIG_FILE = ROOT / "figures" / "unit_cell.png"

VO2 = "#c0392b"
SIO2 = "#aed6f1"
AU = "#f1c40f"


def load_params() -> dict[str, float]:
    raw = json.loads(PARAMS_FILE.read_text(encoding="utf-8"))
    return {p["name"]: float(p["value"]) for p in raw["parameters"]}


def main() -> None:
    p = load_params()
    period, w = p["p"], p["w"]
    radii = [p["r1"], p["r2"], p["r3"]]
    h, t_vo2, t_au = p["h"], p["t_VO2"], p["t_Au"]

    fig, (ax_top, ax_side) = plt.subplots(1, 2, figsize=(9.5, 4.3))

    # --- Top view: three concentric VO2 rings inside the unit cell ---
    half = period / 2
    ax_top.add_patch(Rectangle((-half, -half), period, period,
                               facecolor=SIO2, edgecolor="black", lw=1.0))
    for r in radii:
        ax_top.add_patch(Annulus((0, 0), r, w, facecolor=VO2, edgecolor="none"))
    ax_top.set_xlim(-half - 2, half + 2)
    ax_top.set_ylim(-half - 2, half + 2)
    ax_top.set_aspect("equal")
    ax_top.set_title(f"Top view: VO$_2$ ring resonators (period p = {period:g} $\\mu$m)")
    ax_top.set_xlabel(r"x ($\mu$m)")
    ax_top.set_ylabel(r"y ($\mu$m)")
    # Stack the radius labels along +y at each ring so they never overlap.
    for r, name in zip(radii, ["r1", "r2", "r3"]):
        ax_top.annotate(f"{name} = {r:g} $\\mu$m", (0, r), fontsize=8, color="white",
                        ha="center", va="center",
                        bbox=dict(boxstyle="round,pad=0.15", fc="#7b241c",
                                  ec="none", alpha=0.85))

    # --- Side view: VO2 / SiO2 / Au layer stack (thickness not to scale) ---
    stack = [("Au ground plane", t_au, AU),
             ("SiO$_2$ spacer", h, SIO2),
             ("VO$_2$ rings", t_vo2, VO2)]
    y = 0.0
    for label, thick, color in stack:
        draw_t = max(thick, 1.2)  # exaggerate the thin VO2 layer for visibility
        ax_side.add_patch(Rectangle((0, y), 10, draw_t, facecolor=color,
                                    edgecolor="black", lw=0.8))
        ax_side.annotate(f"{label}  ({thick:g} $\\mu$m)", (10.4, y + draw_t / 2),
                         va="center", fontsize=8)
        y += draw_t
    ax_side.set_xlim(0, 20)
    ax_side.set_ylim(-1, y + 1)
    ax_side.set_aspect("auto")
    ax_side.axis("off")
    ax_side.set_title("Side view: layer stack (thickness not to scale)")

    fig.suptitle("VO$_2$ THz metamaterial absorber — unit cell", fontsize=12)
    fig.tight_layout(rect=(0, 0, 1, 0.96))
    FIG_FILE.parent.mkdir(exist_ok=True)
    fig.savefig(FIG_FILE, dpi=150)
    print(f"Figure written: {FIG_FILE}")


if __name__ == "__main__":
    main()
