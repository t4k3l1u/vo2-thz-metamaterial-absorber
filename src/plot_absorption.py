"""Reproduce the broadband perfect-absorption result of Wu et al. (2021).

Reads the CST-exported S-parameters of the VO2 metasurface (metallic / "on"
state) and computes the absorptance from first principles:

    A(f) = 1 - R(f) - T(f),   with T(f) = 0  (opaque gold ground plane)
         = 1 - |S11(f)|^2

The script regenerates the absorptance spectrum and prints the headline
metrics (peak absorptance, >90% bandwidth) so a reader can verify the
reproduction without access to CST.

Reference
---------
G. Wu, X. Jiao, Y. Wang, Z. Zhao, Y. Wang, and J. Liu,
"Ultra-wideband tunable metamaterial perfect absorber based on vanadium
dioxide," Opt. Express 29, 2703-2711 (2021).
"""

from __future__ import annotations

from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt

# Absorptance threshold used to report the operating band, following the paper.
ABS_THRESHOLD = 0.90

DATA_FILE = Path(__file__).resolve().parents[1] / "data" / "S-parameters_metallic.txt"
FIG_FILE = Path(__file__).resolve().parents[1] / "figures" / "absorption_broadband.png"


def load_s11(path: Path) -> tuple[np.ndarray, np.ndarray]:
    """Load a CST S-parameter export: columns are freq[THz], Re(S11), Im(S11)."""
    data = np.loadtxt(path)
    freq = data[:, 0]
    s11 = data[:, 1] + 1j * data[:, 2]
    return freq, s11


def absorptance(s11: np.ndarray) -> np.ndarray:
    """A = 1 - |S11|^2 for a single-port, opaque (ground-backed) absorber."""
    return 1.0 - np.abs(s11) ** 2


def operating_band(
    freq: np.ndarray, absorp: np.ndarray, threshold: float
) -> tuple[float, float, float, int]:
    """Return (f_low, f_high, bandwidth, n_bands) for the widest *contiguous*
    region above ``threshold``.

    ``n_bands`` is the number of disjoint above-threshold regions; reporting the
    widest contiguous one avoids overstating the bandwidth when the spectrum has
    multiple separated absorption windows.
    """
    idx = np.where(absorp >= threshold)[0]
    if idx.size == 0:
        return float("nan"), float("nan"), 0.0, 0
    runs = np.split(idx, np.where(np.diff(idx) != 1)[0] + 1)
    widest = max(runs, key=lambda r: freq[r[-1]] - freq[r[0]])
    f_lo, f_hi = float(freq[widest[0]]), float(freq[widest[-1]])
    return f_lo, f_hi, f_hi - f_lo, len(runs)


def main() -> None:
    freq, s11 = load_s11(DATA_FILE)
    absorp = absorptance(s11)
    reflect = np.abs(s11) ** 2

    _, _, _, n_bands = operating_band(freq, absorp, ABS_THRESHOLD)
    peak_a = float(absorp.max())
    peak_f = float(freq[absorp.argmax()])

    # Envelope: first-to-last crossing of the threshold. Within it, report the
    # deepest dip so a marginal sub-threshold notch is stated, not hidden.
    above = absorp >= ABS_THRESHOLD
    env_lo, env_hi = float(freq[above].min()), float(freq[above].max())
    in_env = (freq >= env_lo) & (freq <= env_hi)
    dip_a = float(absorp[in_env].min())
    dip_f = float(freq[in_env][absorp[in_env].argmin()])

    print(f"Frequency range      : {freq.min():.2f} - {freq.max():.2f} THz ({freq.size} points)")
    print(f"Peak absorptance     : {peak_a:.3f} at {peak_f:.2f} THz")
    print(f">{ABS_THRESHOLD:.0%} envelope        : {env_lo:.2f} - {env_hi:.2f} THz  (span {env_hi - env_lo:.2f} THz)")
    if n_bands > 1:
        print(f"Within envelope      : absorptance dips to {dip_a:.3f} at {dip_f:.2f} THz "
              f"({n_bands} disjoint >={ABS_THRESHOLD:.0%} sub-bands)")
    print("Paper (Wu et al. 2021): >90% over 2.34 - 5.64 THz, bandwidth 3.30 THz")

    fig, ax = plt.subplots(figsize=(7.0, 4.2))
    ax.plot(freq, absorp, color="#1f4e79", lw=1.8, label="Absorptance $A = 1-|S_{11}|^2$")
    ax.plot(freq, reflect, color="#c0392b", lw=1.2, ls="--", label="Reflectance $R = |S_{11}|^2$")
    ax.axhline(ABS_THRESHOLD, color="gray", lw=0.8, ls=":")
    ax.axvspan(env_lo, env_hi, color="#1f4e79", alpha=0.08,
               label=f"$\\geq$90% envelope: {env_lo:.2f}-{env_hi:.2f} THz")
    if n_bands > 1:
        ax.plot([dip_f], [dip_a], "o", color="#c0392b", ms=5)
        ax.annotate(f"dip {dip_a:.3f}", (dip_f, dip_a), textcoords="offset points",
                    xytext=(0, -14), ha="center", fontsize=8, color="#c0392b")
    ax.set_xlabel("Frequency (THz)")
    ax.set_ylabel("Absorptance / Reflectance")
    ax.set_title("VO$_2$ metasurface absorber (metallic state) — reproduction of Wu et al. (2021)")
    ax.set_xlim(freq.min(), freq.max())
    ax.set_ylim(0, 1.02)
    ax.legend(loc="center right", fontsize=8, framealpha=0.9)
    ax.grid(alpha=0.3)
    fig.tight_layout()
    FIG_FILE.parent.mkdir(exist_ok=True)
    fig.savefig(FIG_FILE, dpi=150)
    print(f"Figure written       : {FIG_FILE}")


if __name__ == "__main__":
    main()
