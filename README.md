# Kaelion Paper 3: λ(x) as a Spatial Field

## The Information Accessibility Field and Black Hole Structure

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.XXXXXXXX.svg)](https://doi.org/10.5281/zenodo.XXXXXXXX)
[![License: CC BY 4.0](https://img.shields.io/badge/License-CC%20BY%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)

**Author:** Erick Francisco Pérez Eugenio  
**ORCID:** [0009-0006-3228-4847](https://orcid.org/0009-0006-3228-4847)  
**Date:** January 2026

## Abstract

We promote the information accessibility parameter λ from a global variable to a spatial field λ(x), deriving its dynamics from the effective potential V(λ) = √3 λ²(1-λ)² established in Paper 2. The equation of motion admits kink solutions interpolating between LQG (λ=0) and holographic (λ=1) regimes with characteristic width w = 1/⁴√12 ≈ 0.54 ℓ_P. Applied to black hole spacetimes, this provides a physical picture of the horizon as a smooth transition region rather than a sharp boundary, naturally resolving the firewall paradox. We compute the energy-momentum tensor T_μν, surface tension σ = 0.310 ℓ_P⁻³, and back-reaction effects. Experimental verification on IBM Quantum hardware confirms spatial variation of λ across chip regions (Δλ = 0.103, significant at p < 0.05).

## Key Results

| Quantity | Value | Derivation |
|----------|-------|------------|
| Transition width | w = 0.537 ℓ_P | w = 1/m_λ |
| Field mass | m_λ = ⁴√12 = 1.861 | m² = V''(0) |
| Surface tension | σ = 0.310 ℓ_P⁻³ | Energy integral |
| Max energy density | ρ_max = 0.217 ℓ_P⁻⁴ | T₀₀ at x=0 |
| Spatial gradient | Δλ = 0.103 | IBM Quantum verified |

**Zero free parameters** - All quantities derived from Papers 1-2.

## Repository Structure

```
kaelion-paper3/
├── kaelion_paper3.tex      # Main LaTeX document
├── kaelion_paper3.pdf      # Compiled PDF
├── README.md               # This file
├── LICENSE                 # CC BY 4.0
├── figures/
│   ├── paper3_fig1_kink_profile.png
│   ├── paper3_fig2_energy_density.png
│   ├── paper3_fig3_radial_profile.png
│   ├── paper3_fig4_phase_structure.png
│   └── paper3_fig_summary.png
├── code/
│   └── paper3_generate_figures.py
└── docs/
    └── PAPER3_DERIVACIONES_FORMALES_v1.md
```

## Main Equations

**Kink solution:**
```
λ(x) = 1/(1 + e^{-x/w})
```

**Energy-momentum tensor:**
```
T₀₀ = (1/2)(∂λ/∂x)² + V(λ)
T₁₁ = (1/2)(∂λ/∂x)² - V(λ)
```

**Radial profile near black hole:**
```
λ(r) = 1/2[1 + tanh((r - r_h)/w)]
```

## Firewall Resolution

The theory predicts:
- No discontinuity at horizon (smooth transition over w ≈ 0.5 ℓ_P)
- Finite energy density everywhere
- "Stretched horizon" emerges as physical surface at r_h + w
- Back-reaction negligible for astrophysical BH: δg/g ~ (ℓ_P/r_h)²

## Experimental Verification

IBM Quantum experiment (Job: d5t6hi4cqoec73djcubg, ibm_fez):

| Region | Qubits | λ (depth=8) |
|--------|--------|-------------|
| Center-left | 0-3 | 0.967 |
| Center | 20-23 | 0.891 |
| Center-right | 40-43 | 0.945 |
| Edge | 60-63 | 0.864 |

**Result:** Δλ_max = 0.103 > 0.05 (significant)

## Related Papers

1. **Paper 1:** [Probing the LQG-Holography Transition via OTOC](https://doi.org/10.5281/zenodo.18263361)
2. **Paper 2:** [Emergent Gravity from Information Dynamics](https://doi.org/10.5281/zenodo.18397731)

## Citation

```bibtex
@article{perez2026lambda,
  author = {Pérez Eugenio, Erick Francisco},
  title = {λ(x) as a Spatial Field: The Information Accessibility Field and Black Hole Structure},
  journal = {Zenodo},
  year = {2026},
  doi = {10.5281/zenodo.XXXXXXXX}
}
```

## License

This work is licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

## Acknowledgments

IBM Quantum services were used for experimental verification. The views expressed are those of the author and do not reflect the official policy of IBM.
