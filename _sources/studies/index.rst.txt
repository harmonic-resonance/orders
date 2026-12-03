:navigation: header
:order: 25
:nav_title: Studies

=============================================
Parametric Tuning, Modal & Groove Studies
=============================================

.. rubric:: Exact Rational Scales, Euler's Tonnetz, Gregorian Modes & Euclidean Cycles

Ptolemaic / Zarlino 5-Limit Scale & Euler *Gradus Suavitatis*
-------------------------------------------------------------

:data:`harmonic_resonance.orders.PTOLEMAIC_JUST_SCALE` encodes pure 5-limit consonance ratios alongside Leonhard Euler's 1739 prime-factor consonance index ``G(p/q) = 1 + sum(p_i - 1)``:

.. list-table::
   :header-rows: 1
   :widths: 26 16 18 20 20

   * - Scale Degree
     - Just Ratio
     - Cents
     - Euler Gradus ``G``
     - Pythagorean Equivalent
   * - Unison (Do)
     - ``1/1``
     - ``0.00``
     - ``1``
     - ``1/1``
   * - Major Whole Tone (Re)
     - ``9/8``
     - ``203.91``
     - ``8``
     - ``9/8``
   * - Just Major Third (Mi)
     - ``5/4``
     - ``386.31``
     - ``7``
     - ``81/64`` *(differs by 81/80)*
   * - Perfect Fourth (Fa)
     - ``4/3``
     - ``498.04``
     - ``5``
     - ``4/3``
   * - Perfect Fifth (Sol)
     - ``3/2``
     - ``701.96``
     - ``4``
     - ``3/2``
   * - Just Major Sixth (La)
     - ``5/3``
     - ``884.36``
     - ``7``
     - ``27/16`` *(differs by 81/80)*
   * - Just Major Seventh (Ti)
     - ``15/8``
     - ``1088.27``
     - ``10``
     - ``243/128``
   * - Octave (Do')
     - ``2/1``
     - ``1200.00``
     - ``2``
     - ``2/1``

.. figure:: ../_static/images/euler_tonnetz_orders.svg
   :alt: Euler 1739 5-Limit Harmonic Tonnetz and Monochord Ladder
   :align: center

   Standalone SVG generated via ``harmonic-orders render-svg``.

Eight Gregorian Church Modes (Octoechos) & Euclidean Grooves
------------------------------------------------------------

- **Monastic Chant Modes** (``harmonic-orders modes``): Pairs four finals (``D, E, F, G``) into Authentic (Modes I, III, V, VII) and Plagal (Modes II, IV, VI, VIII) ranges with exact reciting tones (Tenors) feeding ``harmonic-resonance/chants``.
- **Euclidean Grooves** (``harmonic-orders rhythm k n``):
  - Tresillo ``E(3, 8)`` → ``x..x..x.``
  - Cinquillo ``E(5, 8)`` → ``x.xx.xx.``
  - Bossa Nova ``E(5, 16)`` → ``x..x..x..x..x...``
  - West African Bell ``E(7, 12)`` → ``x.xx.x.xx.xx``
- **Hornbostel–Sachs Organology** (``harmonic-orders organology``): Decimal acoustic classes ``1`` Idiophones, ``2`` Membranophones, ``3`` Chordophones, ``4`` Aerophones, ``5`` Electrophones — aligning multitrack ``groove`` stems directly with library classification principles in ``photon-platform/orders``.
