:navigation: header
:order: 20
:nav_title: Canon

=================================
Musical & Harmonic Seed Canon
=================================

.. rubric:: 18 Foundational Works Across Four Pillars (18 Targeted Diagrams & Plates)

The authoritative shelf lives in ``resources/shelf.json`` and is queryable via ``harmonic-orders shelf --json``.

.. list-table::
   :header-rows: 1
   :widths: 18 32 14 10 26

   * - Pillar
     - Classic Works & Canons
     - Rights
     - Stage
     - Key Plates & Parametric Models
   * - **Tuning & Temperament**
     - **Euclid** (*Sectio Canonis*, Pilot #1), Aristoxenus, **Ptolemy** (*Harmonika*), Boethius, **Zarlino** (*Senario*), **Euler** (*Tentamen / Tonnetz*, Pilot #2), Helmholtz, **Partch** (*Genesis of a Music*)
     - 7 PD / 1 Ref
     - ``stage_5``
     - 3-limit Pythagorean, 5-limit Just Intonation, exact commas, *Gradus Suavitatis*, 11-limit Tonality Diamond, *Tonnetz* SVG.
   * - **Modes, Chant & Counterpoint**
     - **Guido of Arezzo** (*Micrologus* & Hand), **Eight Church Modes** (*Octoechos*), **Rameau** (*Traité*), **Fux** (*Gradus ad Parnassum*), **Hugo Riemann** (*P/L/R*)
     - Public Domain
     - ``stage_5``
     - 8 Gregorian modes (``chants`` / Mount Angel), 5 Counterpoint species, root-inversion normalization (``chordulator``).
   * - **Rhythm, Meter & Groove**
     - **Philippe de Vitry** (*Ars Nova*), **Euclidean Rhythms / Clave / Tala** (Bjorklund / Toussaint), **Slonimsky** (*Thesaurus*)
     - PD / Open / Ref
     - ``stage_5``
     - Mensural trees, Bjorklund ``E(k,n)`` groove generator (``groove`` / ``midiator``), symmetrical scales.
   * - **Organology & Notation**
     - **Hornbostel–Sachs** (1914 Decimal Instrument Classification), **MIDI / MusicXML / CSML**
     - PD / Open
     - ``stage_5``
     - Dewey-derived acoustic vibration tree for ``groove`` stems & ``soundfonts``; open score/chord stack.
