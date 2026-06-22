# Additional CST observations (not shipped as reproducible data)

These results were produced in the original CST project but are **not** included as reproducible data in this repository. 

## Field distribution at 5.19 THz

A field monitor at the 5.19 THz absorption peak shows the in-plane electric field concentrated mainly in the gap between the middle and inner rings, with weaker field between the outer and middle rings. This indicates the absorption is driven by inter-ring coupling.

## VO2 conductivity tunability

Sweeping the VO2 conductivity from 200 S/m to 2e5 S/m raises the peak absorptance from a few percent toward near unity while the centre frequency stays roughly fixed, reflecting the insulator to metal phase transition. The exported sweep behaves non-monotonically near the centre frequency and is not directly comparable to the shipped normal-incidence result.

## Angle and polarization robustness

An angle sweep (incidence / polarization, 0 to 90 degrees) shows the absorber is polarization-insensitive by symmetry and stays above 75% absorptance up to about 55 degrees of incidence, beyond which the bandwidth widens and absorptance drops.

## Why these are not shipped

Each result depends on a specific excitation condition that differs from the headline normal-incidence case, so bundling them as comparable data would be misleading. Only the normal-incidence metallic-state spectrum is shipped as a verifiable reproduction (see [`../README.md`](../README.md)).
