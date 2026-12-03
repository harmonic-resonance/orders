===========================
Harmonic Resonance • orders
===========================

**Visit the Online Archive:** `https://harmonic-resonance.github.io/orders <https://harmonic-resonance.github.io/orders>`_

.. image:: docsrc/_static/images/euler_tonnetz_orders.svg
   :alt: Euler 1739 5-Limit Harmonic Tonnetz and Monochord Consonance Ladder
   :align: center

Classic musical, harmonic, tuning, modal, counterpoint, rhythmic, and organological orders — pairing GEOMETOR-style primary diagram capture (*Sectio Canonis*, Zarlino's *Senario*, Euler's *Speculum Musicum*, the Guidonian Hand, Hornbostel–Sachs) with exact-rational parametric engines feeding `groove`, `chants`, `chordulator`, `midiator`, and `phi-midi`.

Core Capabilities
-----------------

- **Curated Musical Orders Shelf** (``resources/shelf.json``): 18 classic canons across *Tuning & Temperament*, *Modes, Chant & Counterpoint*, *Mensural & Groove Cycles*, and *Organology & Notation*.
- **Exact-Rational Tuning & Tonnetz Engine** (``harmonic_resonance.orders.parametric``): Pythagorean 3-limit & Ptolemaic/Zarlino 5-limit scales, exact Pythagorean (``531441/524288``) & syntonic (``81/80``) commas, Leonhard Euler's *Gradus Suavitatis*, Harry Partch's 11-limit Tonality Diamond, and standalone Euler 5-limit *Tonnetz* SVG export.
- **Modes, Counterpoint, Groove & Organology**: Eight Gregorian Church Modes (linking ``chants`` and Mount Angel Abbey), Fux's Five Species of Counterpoint, Hornbostel–Sachs decimal instrument classes (cousin to Dewey/UDC), and Bjorklund Euclidean groove rhythms (``E(3,8)``, ``E(5,8)``, ``E(5,16)``, ``E(7,12)``).

Quick Start
-----------

.. code-block:: bash

   PYTHONPATH=src python3 -m harmonic_resonance.orders summary
   PYTHONPATH=src python3 -m harmonic_resonance.orders scale ptolemaic
   PYTHONPATH=src python3 -m harmonic_resonance.orders rhythm 5 8
   PYTHONPATH=src python3 -m harmonic_resonance.orders modes
   PYTHONPATH=src python3 demos/demo.py
