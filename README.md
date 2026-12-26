# Analytical Modeling of Axial Electric Field Attenuation Inside the Morin Cavity

This component implements the analytical electrostatic modeling of the **inverse-cube axial electric field attenuation** ($E_{\text{int}}(x) \propto x^{-3}$) inside an **Asymmetric hollow anode cavity** ($a = 10.0\ \text{mm}$) downstream of a Bethe capillary aperture ($r_{\text{ori}} = 0.2154\ \text{mm}$). By solving the Bethe dipole penetration profile under a peak focal field of $E_{\text{peak}} = 5.0 \times 10^{11}\ \text{V/m}$, the model quantifies the rapid decay of fringe fields and verifies the establishment of a quasi-field-free drift region inside the cavity.

## 📊 Visual Output

The script renders a high-resolution semilogarithmic attenuation curve contrasting the near-aperture fringe region with the internal drift cavity:

* **Near-Aperture Fringe Zone ($x \leq 3r_{\text{ori}}$):** Highlights the immediate high-field penetration region up to the fringe limit ($x = 0.65\ \text{mm}$), where the residual electric field drops to $E_{\text{int}} = 1.96 \times 10^9\ \text{V/m}$.
* **Field-Free Drift Cavity ($x > 1.0\ \text{mm}$):** Delimits the interior plasma trapping volume, tracking attenuation across the drift benchmark ($x = 2.0\ \text{mm}$, $E_{\text{int}} = 6.63 \times 10^7\ \text{V/m}$) down to the rear cavity wall ($x = 10.0\ \text{mm}$, $E_{\text{int}} = 5.30 \times 10^5\ \text{V/m}$).
* **Bethe Dipole Decay Profile:** Plots the continuous analytical $x^{-3}$ attenuation curve alongside callout annotations for critical axial benchmarks.

## 🛠️Technical Details & Specifications

* **Mathematical Foundations:**
  * *Bethe Dipole Axial Decay (Eq. S. III. 50):* Evaluates the residual axial field inside the cavity for $x > r_{\text{ori}}$ via $E_{\text{int}}(x) = \frac{r_{\text{ori}}^3 E_{\text{peak}}}{3\pi x^3}$.
  * *Geometric & Electrostatic Parameters:* Capillary aperture radius $r_{\text{ori}} = 0.2154\ \text{mm}$, peak focal field $E_{\text{peak}} = 5.0 \times 10^{11}\ \text{V/m}$, and cavity depth $a = 10.0\ \text{mm}$.
* **Core Dependencies:** `numpy`, `matplotlib`.
* **Execution Paradigm:** Evaluates 1,000 logarithmically spaced axial coordinates over $x \in [0.25, 10.0]\ \text{mm}$ to generate a publication-ready semilogarithmic plot.

## 🚀 Quick Start

1. Ensure you have the dependencies installed:
```bash
pip install numpy matplotlib
```

2. Run the computational script:
```bash
python axial_field_attenuation_asymmetric_cavity.py
```

## ⚖️ Legal Notice & Institutional Disclaimer

### Copyright & Intellectual Property
**Second Edition: Expanded and Revised**
© 2026, Javier Hidalgo Fernández. All rights reserved.
**ISBN:** 979-81-5319-284-0 
**D.L.:** CO 2406-2026

Without the written authorization of the copyright holder, the reproduction of this work, in whole or in part, is strictly prohibited. This explicitly includes the extraction, isolation, translation, or reuse for commercial purposes of the all-original Python source code scripts, and technical illustrations.

### Institutional Disclaimer & Academic Independence Statement
This academic work is an independent development that builds upon the public solution to the “Week 15: Maximal gravity” problem authored by David Morin (Department of Physics, Harvard University) on December 23, 2002. The simulations and adaptations to the electric field presented herein were designed, coded, and executed independently using Python, without the intervention of the original author.  This publication is an independent academic endeavor and is not affiliated with, sponsored by, or endorsed by David Morin or Harvard University.

### Digital Registry & Indexing
This volume and its associated technical supplements are officially registered in the **Safe Creative** international copyright registry under the verification tracking code: `2612208007842`. 

In strict compliance with global Open Science paradigms, the preliminary research manuscripts, source datasets, and executable computational models linked to this monograph are permanently archived and indexed for scholarly review across international scientific repositories, including **Zenodo (CERN)** and the **ResearchGate Scientific Network**.

* **Zenodo (CERN):** *https://zenodo.org/search?q=metadata.creators.person_or_org.name%3A%22Hidalgo%20Fern%C3%A1ndez%2C%20Javier%22&l=list&p=1&s=10&sort=bestmatch*

* **ResearchGate:**
*https://www.researchgate.net/profile/Javier-Hidalgo-Fernandez-2*

## 📄 Open-Source Code License

The computational Python source code contained in this repository is distributed openly under the **Creative Commons Attribution-NonCommercial-NoDerivatives 4.0 International License (CC BY-NC-ND 4.0)**.

Under the explicit legal provisions of this Creative Commons framework:
* **Attribution (BY):** You must give appropriate credit, provide a link to the license, and indicate if changes were made.
* **Non-Commercial (NC):** You may not use this material or the underlying source code for commercial purposes, commercial distributions, or direct financial gain.
* **No-Derivatives (ND):** If you remix, transform, or build upon the material, you may not distribute the modified material or derivative source code.
