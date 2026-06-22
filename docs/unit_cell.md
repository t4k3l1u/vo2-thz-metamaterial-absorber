# Unit cell, material model, and simulation setup

This note documents the design as built in CST Microwave Studio. It is written from the model parameters in [`../data/unit_cell_parameters.json`](../data/unit_cell_parameters.json) and the project report, not from the source paper's text.

## Geometry

A single periodic unit cell (period `p = 30 µm`) contains three concentric VO₂ ring resonators on top of an SiO₂ spacer backed by a gold ground plane:

| Layer (top → bottom) | Material | Thickness |
|---|---|---|
| Ring resonators | VO₂ | 0.2 µm |
| Spacer | SiO₂ | 9 µm |
| Ground plane | Au | 2 µm |

Ring radii: `r1 = 12 µm`, `r2 = 8 µm`, `r3 = 4 µm`; ring width `w = 3 µm`.

The spacer thickness (9 µm) is close to a quarter of the in-medium wavelength at the design frequency, which sets up the Fabry–Pérot-like cavity condition that, together with the overlapping ring resonances, produces the wide absorption band.

## Materials

- **VO₂** — Drude model,

  $$\varepsilon(\omega) = \varepsilon_\infty - \frac{\omega_p^2}{\omega^2 + i\gamma\omega}$$

  with $\varepsilon_\infty = 12$ and collision frequency $\gamma = 5.75\times10^{13}\ \text{rad/s}$. The plasma frequency scales with conductivity as $\omega_p(\sigma) = \sqrt{\sigma\,\omega_p(\sigma_0)^2 / \sigma_0}$, with reference $\sigma_0 = 3\times10^5\ \text{S/m}$ and $\omega_p(\sigma_0) = 1.4\times10^{15}\ \text{rad/s}$. The shipped data uses the metallic state $\sigma = 2\times10^5\ \text{S/m}$, giving $\omega_p \approx 1.14\times10^{15}\ \text{rad/s}$.
- **SiO₂** — lossless dielectric, εr = 3.8.
- **Au** — conductor, σ = 4.56×10⁷ S/m.

The VO₂ insulator-to-metal transition (σ from ~200 S/m to 2×10⁵ S/m) is the tuning mechanism in the original paper.

## Boundary conditions and excitation

- Unit-cell (periodic / Floquet) boundaries in x and y.
- Open (PML) boundary above the structure; the gold ground plane terminates the bottom, so transmission $T = 0$.
- Floquet-port plane-wave excitation from above at **normal incidence (θ = 0°)**. The rotationally symmetric concentric-ring geometry makes the response polarization-insensitive, matching the paper's primary configuration.
- Output: reflection coefficient S11 over 1–8 THz, exported as `freq[THz], Re(S11), Im(S11)`.

> The shipped `S-parameters_metallic.txt` is the normal-incidence, metallic-state result. A separate oblique-incidence angle sweep existed in the original CST project but is **not** included here, because it was run under a different excitation condition and is not directly comparable to this headline result. (Stale `Theta`/`Phi` values from that sweep were removed from `unit_cell_parameters.json` to avoid confusion.)

## Absorptance

With $T = 0$ (opaque ground plane), the absorptance is

$$A(f) = 1 - R(f) = 1 - |S_{11}(f)|^2$$

This is the relation implemented in both `src/plot_absorption.py` and the original `src/matlab/absorbance.m`.
