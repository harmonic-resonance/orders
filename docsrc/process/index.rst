:navigation: header
:order: 15
:nav_title: Process

================================================
Gathering, Diagram Capture & Parametric Process
================================================

.. rubric:: Shared Cross-Org Orders Protocol v1.0 Applied to Classical Music Theory & Acoustic Systems

``harmonic-resonance/orders`` runs the identical **6-stage Orders Protocol v1.0** shared across all five phi ARCHITECT organizations:

1. **Shelf Curation (`resources/shelf.json`)**: Record primary treatises, rights status, verified archival URLs (Internet Archive, ETH e-rara, Gallica BnF, W3C), targeted plates, and parametric goals.
2. **Verified Archival Mirroring (`harvester.py`)**: Mirror public-domain and open-standard works into git-ignored ``resources/mirror/<slug>/`` with SHA-256 provenance in ``resources/provenance.json``.
3. **Folio Ingestion (`publish folio-ingest`)**: Render 300-DPI lossless ``<NNNN>.png`` scans and map every monochord figure, staff example, and table in ``structure_map.json``.
4. **Vision Transcription & Diagram Capture (`publish folio`)**: Read scans directly via multimodal vision (**never PDF OCR**); calibrate geometric monochords, *Tonnetz* lattices, and mensural tables as interactive ``.euclid-graphic`` SVGs while preserving historic plates like the Guidonian Hand as inverted dark-plate rasters.
5. **Codex Compilation (`publish assemble` + `publish build`)**: Compile multi-track ``:layout: book`` editions alongside summaries and notes.
6. **Exact Parametric Modeling (`src/harmonic_resonance/orders/parametric.py`)**: Keep every pitch ratio exact in ``fractions.Fraction``, prove commas and Euler *Gradus Suavitatis* algorithmically, and emit SVGs, tuning tables, and rhythmic patterns for ``groove``, ``chordulator``, ``chants``, and ``phi-midi``.
