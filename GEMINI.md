# Harmonic Resonance • `orders` (`harmonic-resonance/orders`)

Classic musical, harmonic, tuning, modal, counterpoint, rhythmic, and organological orders — uniting Quadrivium harmonic canons (Euclid *Sectio Canonis*, Aristoxenus, Ptolemy, Boethius, Zarlino, Euler *Tonnetz*, Helmholtz, Partch, Guido of Arezzo, Gregorian Octoechos, Rameau, Fux, Riemann, Ars Nova, Euclidean groove geometry, Hornbostel–Sachs) with exact-rational parametric Python engines feeding [`harmonic-resonance/groove`](file:///home/phi/PROJECTS/harmonic-resonance/groove/GEMINI.md), `chants`, `chordulator`, `midiator`, `phi-midi`, and `soundfonts`.

---

## 1. Repository Identity & Shared Orders Protocol

- **Organization**: `harmonic-resonance` (`Harmonic Resonance`)
- **Package**: `harmonic_resonance.orders` (`src/harmonic_resonance/orders/`, Python 3.13 stdlib-only)
- **CLI**: `harmonic-orders` (`summary`, `shelf`, `scale`, `gradus`, `diamond`, `modes`, `counterpoint`, `rhythm`, `organology`, `harvest-plan`, `render-svg`, `--json`)
- **Cross-Org Peers**: Part of the 5-org **Orders Protocol v1.0** constellation alongside `phiarchitect/orders`, `photon-platform/orders`, `geometor/orders`, and `phi-WORKS/orders`.

---

## 2. Key Modules & Paths

- `resources/shelf.json` — Master shelf of 18 classical musical & acoustic works across 4 pillars (`tuning-temperament`, `modes-chant-counterpoint`, `rhythm-meter-groove`, `organology-notation`) tracking 18 targeted diagrams/plates.
- `src/harmonic_resonance/orders/catalog.py` & `harvester.py` — Shared Orders Protocol v1.0 typed catalog loader and SHA-256 rights-aware archival harvester.
- `src/harmonic_resonance/orders/parametric.py` — Exact-rational (`fractions.Fraction`) **Pythagorean 3-limit** & **Ptolemaic/Zarlino 5-limit Just Intonation** scales, exact commas (`531441/524288`, `81/80`), **Euler *Gradus Suavitatis***, **Harry Partch odd-limit Tonality Diamond**, **Eight Gregorian Church Modes**, **Fux Five Species of Counterpoint**, **Hornbostel–Sachs** decimal organology, **Euclidean Rhythm** Bjorklund generator (`E(k, n)`), and standalone **Euler 5-limit *Tonnetz* SVG** generator.
- `docsrc/` — Sphinx Foundation portal documenting the Orders Protocol, seed canon, and parametric harmonic studies.

---

## 3. Guardrails

1. **Exact Rational Pitch Algebra**: Keep all tuning ratios, commas, and Tonality Diamond entries exact via `fractions.Fraction`; compute logarithmic cents solely as a read-only display readout.
2. **Rights Hygiene & Mirror Isolation**: Never commit PDFs or `resources/mirror/` downloads to git. Automated harvesting applies strictly to `public_domain` and `open_standard` works.
3. **Strict Write Boundary**: Do not modify `photon-platform/publish`, `photon-platform/clerk`, `harmonic-resonance/groove`, or sibling org repos unless explicitly requested.

---

## 4. Verification Commands (Offline Sandbox Safe)

```bash
pytest /home/phi/PROJECTS/harmonic-resonance/orders/tests -c /home/phi/PROJECTS/harmonic-resonance/orders/pyproject.toml
ruff check --no-cache /home/phi/PROJECTS/harmonic-resonance/orders/src /home/phi/PROJECTS/harmonic-resonance/orders/tests /home/phi/PROJECTS/harmonic-resonance/orders/demos
publish build --repo /home/phi/PROJECTS/harmonic-resonance/orders --jobs 4 --json
```
