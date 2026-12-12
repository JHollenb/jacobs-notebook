# Atomic orbitals and closed light

This browser viewer compares electron density in ordinary position space with the closed Maxwell flow on the round Poincaré homology sphere. All 118 elements are available as a screened neutral atom and as a one-electron Coulomb system. The latter is a neutral atom for hydrogen and an ion for every other element.

## Open the viewer

From this folder, serve the site and open the address below. The browser needs no packages, external scripts, or runtime data downloads.

```sh
python3 -m http.server 8000 --bind 127.0.0.1
```

[Open the local viewer](http://127.0.0.1:8000/)

- **Compare the models.** One element selector updates both the electron density and the preprint’s Number field. The Maxwell flow and zeta address sit below them. Each canvas uses its own coordinates. Select a zero and branch, then choose **Apply phase to Maxwell flow** to set the polarization in the quotient panel. The separate preprint view is also available.
- **One electron.** Switch between the two $2p$ states with $m=\pm1$. Their position probability densities coincide. Their orbital probability currents have opposite directions. The arrows show direction at representative positions. The scale bar and the 90% radius allow comparison after the camera fits each element.
- **Neutral atom.** Select the whole electron cloud or an occupied subshell. The full cloud averages over direction and distinguishes the highest occupied principal shell from the inner shells. A selected subshell can display a representative $m=0$ orbital.
- **Closed light.** Drag either view to rotate it. In the dodecahedral chart the arrows follow the exact Maxwell flow on the round quotient. Changing the polarization phase rotates $E$ and $B$ while preserving the energy flux and stress. One pair of opposite faces is marked.

## Models

The companion analysis derives the signed curl spectrum of the round quotient and the exact Maxwell return on the preprint’s prescribed bounce. [Maxwell spectra and exact return on the Poincaré sphere](../../../math/maxwell-return-on-the-poincare-sphere.md)

**One-electron atom.** The spinless nonrelativistic point-Coulomb model uses a fixed nucleus. Energies scale as $Z^2/n^2$ and lengths as $1/Z$. Relativistic corrections become important at high $Z$. [Fock’s Coulomb study](https://doi.org/10.1007/BF01336904)

**Neutral atom.** The input is an occupied-subshell configuration. Slater screening supplies a constant effective charge for each occupied subshell, used here with the hydrogenic Laguerre radial functions. The radial samples have density $r^2|R_{n\ell}(r)|^2$. The full spherical cloud mixes these densities with weights proportional to the subshell occupations. The representative $m=0$ cloud uses the angular factor $P_\ell(\cos\theta)^2$. The result is a screened independent-orbital approximation. [Slater’s screening rules](https://doi.org/10.1103/PhysRev.36.57)

**Data.** The generated table keeps atomic number, symbol, name, occupied subshells, and a flag for modeled configurations. It derives from the PubChem snapshot retrieved on 2026-11-26 for the elemental spectroscopy study. The lawrencium row uses the NIST ASD $7p$ assignment. Configurations starting at rutherfordium are modeled inputs, including the PubChem $6d^8 7s^2$ input for darmstadtium. [PubChem data](https://pubchem.ncbi.nlm.nih.gov/rest/pug/periodictable/CSV) · [NIST lawrencium record](https://physics.nist.gov/cgi-bin/ASD/ie.pl?spectra=Lr&units=1&format=0&shells_out=on) · [Darmstadtium](https://pubchem.ncbi.nlm.nih.gov/element/110)

**Maxwell geometry.** The viewer generates the 120 unit quaternions from the two golden quaternion generators in the notebook’s icosahedral calculation. It reduces each sample of the right-circle flow into the left-action Dirichlet cell. The gnomonic chart maps this cell to a Euclidean dodecahedron for display. The prescribed round metric supplies the Maxwell equations. The model displays the field’s stress symmetry on that metric. [Golden quaternion generators](../../../math/golden-reductions-of-the-binary-icosahedral-group-generate-sl2.md#setup-and-notation) · [Closed Maxwell preprint](https://zenodo.org/records/24616012) · [Related Einstein–Maxwell curvature calculation](../einstein-maxwell-volume-gradiometer/README.md)

**Fock comparison.** In the one-electron momentum-space construction, the $n$th bound shell corresponds to degree $n-1$ harmonics on $S^3$. Restricting the left action to $2I$ and averaging gives multiplicity $n a_{n-1}$, where $\sum_d a_d t^d=(1+t^{30})/((1-t^{12})(1-t^{20}))$. The full $n=2$ shell has four spatial modes and the average retains zero. At $n=13$ the average retains 13 of 169 modes, the first excited invariant shell. This is a comparison between the full and invariant spaces of Fock harmonics. [Fock](https://doi.org/10.1007/BF01336904) · [Klein invariants](https://math.ucr.edu/home/baez/icosahedron.pdf) · [Dodecahedral modes](https://arxiv.org/abs/0801.4232)

## Preprint reconstruction

The Number-field panel evaluates the preprint’s $F_n(u,v)$ on the punctured square using $n=Z$. It adds the parity, prime-harmonic, radial, and phase terms over the published fiber states. Hydrogen has two phase labels and an empty prime factorization. The numerical normalization estimates the supremum with polar samples, including directional limits at the puncture. The color map uses the preprint’s $|F_n|/\|F_n\|_\infty$ temperature and wavelength rule. The three-dimensional height, grid, and screen colors are display choices for this implementation. The posted hydrogen montage supplies camera angle labels, and the preprint specifies a two-dimensional scalar field. [Preprint, printed pp. 16–20](https://zenodo.org/records/24616012) · [Hydrogen montage](https://x.com/WhatMathMeans/status/2131797854528188898)

The companion readout uses the preprint’s $E_{N+1}=E_*(1+1/N)$ and Maxwell phase $\sigma\gamma_r/N$ with $N=Z$. It displays the assigned energy and electric amplitude on the prescribed round quotient, and the link carries the chosen phase to the Maxwell panel. The five selectable zero heights are numerical values from the tabulated Riemann zeros. [Preprint, printed pp. 1 and 25](https://zenodo.org/records/24616012) · [Odlyzko’s zero tables](https://www-users.cse.umn.edu/~odlyzko/zeta_tables/)

## Check and regenerate

```sh
node src/checks.mjs
curl -fsSLo /tmp/pubchem-periodic-table.csv https://pubchem.ncbi.nlm.nih.gov/rest/pug/periodictable/CSV
python3 src/build-elements.py /tmp/pubchem-periodic-table.csv src/elements.mjs
```

The check covers all electron counts, radial normalization for every occupied subshell, the one-electron modes at every atomic number, matched $m=\pm1$ clouds, the quaternion-group size, and the first invariant Fock shells. It also checks hand-expanded Number-field values, the visible-band boundaries, and the published Maxwell energy scale. The browser uses deterministic samples for display. The 90% radius is computed from the integrated radial density.
