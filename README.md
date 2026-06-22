# VO₂ THz Metamaterial Perfect Absorber

**A CST reproduction of** G. Wu, X. Jiao, Y. Wang, Z. Zhao, Y. Wang, and J. Liu, *"Ultra-wideband tunable metamaterial perfect absorber based on vanadium dioxide,"* **Opt. Express 29, 2703–2711 (2021).**

This repository reproduces the broadband perfect-absorption result of the paper above with an independently built CST Microwave Studio unit-cell model, and re-derives the absorptance spectrum from the exported S-parameters in Python so the result can be checked without access to CST.

![Absorptance spectrum](figures/absorption_broadband.png)

## Result

The absorber is a sub-wavelength metasurface: three concentric VO₂ ring resonators on an SiO₂ spacer over a gold ground plane. Because the gold plane is optically thick, transmission is zero and the absorptance is

$$A(f) = 1 - R(f) - T(f) = 1 - |S_{11}(f)|^2 \quad (T = 0)$$

In the VO₂ metallic state, at **normal incidence**, the structure absorbs across a wide terahertz band (the geometry is polarization-insensitive by symmetry):

| Metric | This reproduction | Wu et al. (2021) |
|---|---|---|
| ≥90% envelope | 2.37 – 5.65 THz (3.28 THz span) | 2.34 – 5.64 THz (3.30 THz) |
| Peak absorptance | 0.98 (peaks ~2.8 & ~5.2 THz) | ~1.0 (peaks at 2.83 & 5.19 THz) |
| Dip between peaks | 0.895 at ~4.0 THz | reported as a continuous >90% band |

The dual-peak shape, two maxima with a shallow dip between them from the overlapping ring resonances, is reproduced. The dip falls just below 90% (0.895 near 4 THz), so the result is a ≥90% envelope rather than a strictly continuous band; the script reports this.

## Unit cell

![Unit cell](figures/unit_cell.png)

| Parameter | Symbol | Value |
|---|---|---|
| Outer / middle / inner ring radius | r1 / r2 / r3 | 12 / 8 / 4 µm |
| Ring width | w | 3 µm |
| Unit-cell period | p | 30 µm |
| SiO₂ spacer thickness | h | 9 µm |
| VO₂ layer thickness | t(VO₂) | 0.2 µm |
| Gold thickness | t(Au) | 2 µm |

VO₂ is modelled with a Drude permittivity; its insulator-to-metal phase transition (conductivity from ~200 S/m up to 2×10⁵ S/m) is what makes the absorber tunable. The shipped data is the **metallic ("on") state**. See [`docs/unit_cell.md`](docs/unit_cell.md) for the full material model and boundary conditions.

## Reproduce it

```bash
uv run python src/plot_absorption.py   # regenerates figures/absorption_broadband.png + prints metrics
uv run python src/plot_unit_cell.py    # regenerates figures/unit_cell.png from the parameters
```

Without uv, use pip:

```bash
pip install -r requirements.txt
python src/plot_absorption.py
```

`src/plot_absorption.py` reads the CST-exported S-parameters and computes the absorptance with the same $A = 1 - |S_{11}|^2$ relation used in the original MATLAB post-processing ([`src/matlab/absorbance.m`](src/matlab/absorbance.m)).

## Repository layout

| Path | Contents |
|---|---|
| `data/S-parameters_metallic.txt` | CST-exported S11 (freq[THz], Re, Im), VO₂ metallic state |
| `data/unit_cell_parameters.json` | Geometry and VO₂ Drude-model parameters |
| `src/plot_absorption.py` | Python re-derivation of the absorptance spectrum |
| `src/plot_unit_cell.py` | Unit-cell schematic generator |
| `src/matlab/absorbance.m` | Original MATLAB post-processing |
| `docs/unit_cell.md` | Material model, boundary conditions, simulation notes |
| `docs/course-report-notes.md` | Additional CST observations not shipped as reproducible data |
| `figures/` | Generated figures |

## Reference

G. Wu, X. Jiao, Y. Wang, Z. Zhao, Y. Wang, and J. Liu, "Ultra-wideband tunable metamaterial perfect absorber based on vanadium dioxide," *Opt. Express* **29**, 2703–2711 (2021). https://doi.org/10.1364/OE.416227

## License

[MIT](LICENSE) for the code in this repository. The reproduced design concept and reference results belong to the original authors.
