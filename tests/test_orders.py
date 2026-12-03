"""Unit tests for harmonic_resonance.orders tuning, Tonnetz, modes, rhythms, and organology."""

from __future__ import annotations

import xml.etree.ElementTree as ET
from fractions import Fraction

import pytest

from harmonic_resonance.orders import (
    FUX_SPECIES,
    GREGORIAN_MODES,
    HORNBOSTEL_SACHS_CLASSES,
    PTOLEMAIC_JUST_SCALE,
    PYTHAGOREAN_COMMA,
    SYNTONIC_COMMA,
    euclidean_rhythm,
    gradus_suavitatis,
    load_shelf,
    octave_reduce,
    plan_harvest,
    pythagorean_scale,
    render_tonnetz_and_tuning_svg,
    tonality_diamond,
)
from harmonic_resonance.orders.app import run


def test_shelf_loads_and_validates() -> None:
    """Verify resources/shelf.json validates pillars, stages, and harvestable works."""
    shelf = load_shelf()
    summary = shelf.summary()
    assert shelf.imprint.org == "harmonic-resonance"
    assert summary["work_count"] >= 18
    assert summary["plate_count"] >= 18
    assert shelf.get("euler-tentamen-tonnetz-1739") is not None
    assert shelf.get("hornbostel-sachs-organology-1914") is not None


def test_pythagorean_ptolemaic_commas_and_euler_gradus() -> None:
    """Verify exact Pythagorean/syntonic commas and Euler Gradus Suavitatis consonance values."""
    twelve_fifths = Fraction(3, 2) ** 12
    seven_octaves = Fraction(2, 1) ** 7
    assert twelve_fifths / seven_octaves == PYTHAGOREAN_COMMA

    pyth = pythagorean_scale()
    assert len(pyth) == 8
    pyth_major_third = pyth[2].ratio
    just_major_third = PTOLEMAIC_JUST_SCALE[2].ratio
    assert pyth_major_third == Fraction(81, 64)
    assert just_major_third == Fraction(5, 4)
    assert pyth_major_third / just_major_third == SYNTONIC_COMMA

    assert gradus_suavitatis(Fraction(1, 1)) == 1
    assert gradus_suavitatis(Fraction(2, 1)) == 2
    assert gradus_suavitatis(Fraction(3, 2)) == 4
    assert gradus_suavitatis(Fraction(4, 3)) == 5
    assert gradus_suavitatis(Fraction(5, 4)) == 7
    assert octave_reduce(Fraction(9, 4)) == Fraction(9, 8)


def test_tonality_diamond_and_euclidean_rhythms() -> None:
    """Verify Harry Partch Tonality Diamond symmetry and canonical Euclidean groove cycles."""
    diamond = tonality_diamond(11)
    assert len(diamond) == 6
    for i in range(6):
        assert diamond[i][i] == Fraction(1, 1)
    assert euclidean_rhythm(3, 8) == (1, 0, 0, 1, 0, 0, 1, 0)
    assert euclidean_rhythm(5, 8) == (1, 0, 1, 1, 0, 1, 1, 0)
    assert sum(euclidean_rhythm(7, 12)) == 7
    with pytest.raises(ValueError):
        tonality_diamond(6)
    with pytest.raises(ValueError):
        euclidean_rhythm(9, 8)


def test_modes_fux_organology_svg_and_cli() -> None:
    """Verify Gregorian modes, Fux species, Hornbostel–Sachs, valid SVG XML, and CLI."""
    assert len(GREGORIAN_MODES) == 8
    assert len(FUX_SPECIES) == 5
    assert len(HORNBOSTEL_SACHS_CLASSES) == 5
    svg = render_tonnetz_and_tuning_svg()
    root = ET.fromstring(svg)
    assert root.tag.endswith("svg")
    assert 'id="euler-tonnetz"' in svg
    assert len(plan_harvest()) >= 10
    assert run(["summary", "--json"]) == 0
    assert run(["scale", "ptolemaic", "--json"]) == 0
    assert run(["rhythm", "3", "8", "--json"]) == 0
    assert run(["modes", "--json"]) == 0
