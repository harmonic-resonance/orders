"""Exact-rational musical tuning, Tonnetz, modal, counterpoint, groove & organology engines."""

from __future__ import annotations

import math
from dataclasses import dataclass
from fractions import Fraction
from typing import Any
from xml.sax.saxutils import escape

__all__ = [
    "FUX_SPECIES",
    "GREGORIAN_MODES",
    "HORNBOSTEL_SACHS_CLASSES",
    "PTOLEMAIC_JUST_SCALE",
    "PYTHAGOREAN_COMMA",
    "SYNTONIC_COMMA",
    "FuxSpeciesSpec",
    "GregorianModeSpec",
    "InstrumentClassSpec",
    "ScaleStep",
    "cents_from_ratio",
    "euclidean_rhythm",
    "gradus_suavitatis",
    "octave_reduce",
    "pythagorean_scale",
    "render_tonnetz_and_tuning_svg",
    "tonality_diamond",
]

PYTHAGOREAN_COMMA: Fraction = Fraction(531441, 524288)
SYNTONIC_COMMA: Fraction = Fraction(81, 80)


@dataclass(frozen=True, slots=True)
class ScaleStep:
    """Exact rational pitch interval within a tuning canon."""

    degree: int
    name: str
    ratio: Fraction

    @property
    def cents(self) -> float:
        """Logarithmic pitch separation in cents (reference readout only)."""
        return cents_from_ratio(self.ratio)

    @property
    def euler_gradus(self) -> int:
        """Euler's *Gradus Suavitatis* exact consonance index for this interval."""
        return gradus_suavitatis(self.ratio)

    def to_dict(self) -> dict[str, Any]:
        """Serialize scale degree with exact rational string, cents, and Euler gradus.

        Returns:
            JSON-serializable dictionary representation.
        """
        return {
            "degree": self.degree,
            "name": self.name,
            "ratio": f"{self.ratio.numerator}/{self.ratio.denominator}",
            "cents": round(self.cents, 2),
            "euler_gradus": self.euler_gradus,
        }


@dataclass(frozen=True, slots=True)
class GregorianModeSpec:
    """One of the Eight Church Modes (Octoechos) governing Gregorian plainchant."""

    number: int
    name: str
    category: str
    final: str
    tenor: str
    ambitus: str


@dataclass(frozen=True, slots=True)
class FuxSpeciesSpec:
    """One of Johann Joseph Fux's Five Species of strict counterpoint (1725)."""

    species: int
    name: str
    ratio_to_cantus: str
    dissonance_rule: str


@dataclass(frozen=True, slots=True)
class InstrumentClassSpec:
    """Top-level Hornbostel–Sachs (1914) acoustic-decimal organological class."""

    code: str
    name: str
    vibrating_medium: str
    groove_stem_examples: tuple[str, ...]


# Ptolemy (c. 150 CE) / Zarlino (1558) 5-limit Syntonic Diatonic Just Intonation scale.
PTOLEMAIC_JUST_SCALE: tuple[ScaleStep, ...] = (
    ScaleStep(1, "Unison (Do)", Fraction(1, 1)),
    ScaleStep(2, "Major Whole Tone (Re)", Fraction(9, 8)),
    ScaleStep(3, "Just Major Third (Mi)", Fraction(5, 4)),
    ScaleStep(4, "Perfect Fourth (Fa)", Fraction(4, 3)),
    ScaleStep(5, "Perfect Fifth (Sol)", Fraction(3, 2)),
    ScaleStep(6, "Just Major Sixth (La)", Fraction(5, 3)),
    ScaleStep(7, "Just Major Seventh (Ti)", Fraction(15, 8)),
    ScaleStep(8, "Octave (Do')", Fraction(2, 1)),
)


# Eight Gregorian Church Modes (Octoechos) sung in Benedictine monastic liturgy.
GREGORIAN_MODES: tuple[GregorianModeSpec, ...] = (
    GregorianModeSpec(1, "Protus Authenticus (Dorian)", "Authentic", "D", "A", "D–d"),
    GregorianModeSpec(2, "Protus Plagalis (Hypodorian)", "Plagal", "D", "F", "A–a"),
    GregorianModeSpec(3, "Deuterus Authenticus (Phrygian)", "Authentic", "E", "C", "E–e"),
    GregorianModeSpec(4, "Deuterus Plagalis (Hypophrygian)", "Plagal", "E", "A", "B–b"),
    GregorianModeSpec(5, "Tritus Authenticus (Lydian)", "Authentic", "F", "C", "F–f"),
    GregorianModeSpec(6, "Tritus Plagalis (Hypolydian)", "Plagal", "F", "A", "C–c"),
    GregorianModeSpec(7, "Tetrardus Authenticus (Mixolydian)", "Authentic", "G", "D", "G–g"),
    GregorianModeSpec(8, "Tetrardus Plagalis (Hypomixolydian)", "Plagal", "G", "C", "D–d"),
)


FUX_SPECIES: tuple[FuxSpeciesSpec, ...] = (
    FuxSpeciesSpec(
        1,
        "First Species (Note against Note)",
        "1:1",
        "Consonances only (1, 3, 5, 6, 8); contrary/oblique motion into perfect consonances.",
    ),
    FuxSpeciesSpec(
        2,
        "Second Species (Two Notes against One)",
        "2:1",
        "Strong beats consonant; weak beats allow stepwise passing tones.",
    ),
    FuxSpeciesSpec(
        3,
        "Third Species (Four Notes against One)",
        "4:1",
        "Passing tones, neighbor notes, and cambiata figures within stepwise motion.",
    ),
    FuxSpeciesSpec(
        4,
        "Fourth Species (Syncopation / Suspensions)",
        "2:1 tied",
        "Prepared consonance held across strong beat as dissonance, resolved down by step.",
    ),
    FuxSpeciesSpec(
        5,
        "Fifth Species (Florid Counterpoint)",
        "mixed",
        "Free synthesis of Species 1–4 balancing rhythmic momentum and melodic arch.",
    ),
)


HORNBOSTEL_SACHS_CLASSES: tuple[InstrumentClassSpec, ...] = (
    InstrumentClassSpec(
        "1",
        "Idiophones",
        "Solid body of the instrument itself vibrates without stretched strings or membranes",
        ("cymbals", "hi-hat", "clave", "vibraphone", "bells"),
    ),
    InstrumentClassSpec(
        "2",
        "Membranophones",
        "Stretched membrane or drumhead vibrates",
        ("kick drum", "snare drum", "toms", "congas", "timpani"),
    ),
    InstrumentClassSpec(
        "3",
        "Chordophones",
        "One or more stretched strings vibrate",
        ("bass guitar", "electric guitar", "acoustic guitar", "piano", "violin"),
    ),
    InstrumentClassSpec(
        "4",
        "Aerophones",
        "Enclosed or free column of air vibrates",
        ("saxophone", "trumpet", "flute", "pipe organ", "human voice"),
    ),
    InstrumentClassSpec(
        "5",
        "Electrophones",
        "Electronic oscillation, electromagnetic pickup, or digital synthesis generates sound",
        ("synthesizer", "Fender Rhodes", "Hammond organ", "drum machine"),
    ),
)


def octave_reduce(ratio: Fraction) -> Fraction:
    """Fold any positive rational frequency ratio into the fundamental octave ``[1, 2)``.

    Args:
        ratio: Positive frequency ratio.

    Returns:
        Exact reduced :class:`fractions.Fraction` in ``[1, 2)``.

    Raises:
        ValueError: If ``ratio <= 0``.
    """
    if ratio <= 0:
        raise ValueError(f"Frequency ratio must be positive, got {ratio}")
    reduced = ratio
    while reduced >= 2:
        reduced /= 2
    while reduced < 1:
        reduced *= 2
    return reduced


def cents_from_ratio(ratio: Fraction) -> float:
    """Convert an exact frequency ratio to logarithmic cents (1200 cents per octave).

    Args:
        ratio: Positive frequency ratio.

    Returns:
        Pitch interval size in cents.
    """
    return 1200.0 * math.log2(float(ratio))


def _prime_factors(n: int) -> list[int]:
    """Return prime factors of a positive integer with multiplicity."""
    factors: list[int] = []
    divisor = 2
    remaining = n
    while divisor * divisor <= remaining:
        while remaining % divisor == 0:
            factors.append(divisor)
            remaining //= divisor
        divisor += 1
    if remaining > 1:
        factors.append(remaining)
    return factors


def gradus_suavitatis(ratio: Fraction) -> int:
    """Compute Leonhard Euler's 1739 *Gradus Suavitatis* consonance index for a reduced ratio.

    For reduced ``p / q``, Euler's exact formula is ``G(p/q) = 1 + sum(p_i - 1)`` over
    the prime factorization (with multiplicity) of ``p * q``. Lower values indicate
    purer consonance (``1/1 -> 1``, ``2/1 -> 2``, ``3/2 -> 4``, ``4/3 -> 5``, ``5/4 -> 7``).

    Args:
        ratio: Positive rational frequency interval.

    Returns:
        Exact integer Euler *Gradus Suavitatis* value.

    Raises:
        ValueError: If ``ratio <= 0``.
    """
    if ratio <= 0:
        raise ValueError(f"Ratio must be positive, got {ratio}")
    product = ratio.numerator * ratio.denominator
    return 1 + sum(prime - 1 for prime in _prime_factors(product))


def pythagorean_scale() -> tuple[ScaleStep, ...]:
    """Generate the canonical 3-limit Pythagorean diatonic scale from stacked pure fifths (3/2).

    Returns:
        8-element tuple from unison ``1/1`` to octave ``2/1`` sorted ascending.
    """
    steps = [
        ("Unison (C)", octave_reduce(Fraction(1, 1))),
        ("Major Second (D)", octave_reduce(Fraction(3, 2) ** 2)),
        ("Pythagorean Ditone (E)", octave_reduce(Fraction(3, 2) ** 4)),
        ("Perfect Fourth (F)", octave_reduce(Fraction(2, 3))),
        ("Perfect Fifth (G)", octave_reduce(Fraction(3, 2))),
        ("Pythagorean Sixth (A)", octave_reduce(Fraction(3, 2) ** 3)),
        ("Pythagorean Seventh (B)", octave_reduce(Fraction(3, 2) ** 5)),
    ]
    ordered = sorted(steps, key=lambda item: item[1])
    result = [
        ScaleStep(idx, name, ratio)
        for idx, (name, ratio) in enumerate(ordered, start=1)
    ]
    result.append(ScaleStep(8, "Octave (C')", Fraction(2, 1)))
    return tuple(result)


def tonality_diamond(odd_limit: int = 11) -> list[list[Fraction]]:
    """Generate Harry Partch's odd-limit Otonality / Utonality Diamond matrix.

    Args:
        odd_limit: Largest odd integer identity (e.g. ``5``, ``7``, or ``11``).

    Returns:
        Square matrix of exact octave-reduced :class:`fractions.Fraction` intervals
        where rows are Otonalities (numerators) and columns are Utonalities (denominators).

    Raises:
        ValueError: If ``odd_limit < 3`` or even.
    """
    if odd_limit < 3 or odd_limit % 2 == 0:
        raise ValueError(f"odd_limit must be an odd integer >= 3, got {odd_limit}")
    identities = list(range(1, odd_limit + 1, 2))
    return [
        [octave_reduce(Fraction(num, den)) for den in identities]
        for num in identities
    ]


def euclidean_rhythm(pulses: int, steps: int) -> tuple[int, ...]:
    """Generate a maximally even Euclidean rhythm ``E(pulses, steps)`` via Bjorklund's algorithm.

    Args:
        pulses: Number of active beat onsets (``0 <= pulses <= steps``).
        steps: Total cyclic subdivisions (``steps >= 1``).

    Returns:
        Tuple of ``0``/``1`` onset flags of length ``steps``.

    Raises:
        ValueError: If ``steps < 1`` or ``pulses`` lies outside ``[0, steps]``.
    """
    if steps < 1 or pulses < 0 or pulses > steps:
        raise ValueError(f"Require steps >= 1 and 0 <= pulses <= steps; got ({pulses}, {steps})")
    if pulses == 0:
        return tuple(0 for _ in range(steps))
    if pulses == steps:
        return tuple(1 for _ in range(steps))

    groups: list[list[int]] = [[1] for _ in range(pulses)]
    remainder: list[list[int]] = [[0] for _ in range(steps - pulses)]
    while len(remainder) > 1:
        pair_count = min(len(groups), len(remainder))
        new_groups = [groups[i] + remainder[i] for i in range(pair_count)]
        new_remainder = groups[pair_count:] + remainder[pair_count:]
        groups = new_groups
        remainder = new_remainder
    flat = [bit for grp in (groups + remainder) for bit in grp]
    return tuple(flat)


def render_tonnetz_and_tuning_svg() -> str:
    """Render a standalone theme-safe SVG of Euler's 5-limit Tonnetz and Monochord ladder.

    Returns:
        XML-valid SVG document string.
    """
    width = 960
    height = 500
    lines: list[str] = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" '
        f'width="{width}" height="{height}" role="img" '
        'aria-label="Euler 1739 5-Limit Harmonic Tonnetz and Monochord Consonance Ladder">',
        "  <style>",
        "    .svg-bg { fill: #f8f6f1; }",
        "    .panel { fill: #efeae0; stroke: #8b3a3a; stroke-width: 1.3; rx: 8; }",
        "    .major-tri { fill: #b8860b; fill-opacity: 0.22; stroke: #b8860b; stroke-width: 1.2; }",
        "    .minor-tri { fill: #2b5b84; fill-opacity: 0.22; stroke: #2b5b84; stroke-width: 1.2; }",
        "    .edge { stroke: #4a5568; stroke-width: 1.3; }",
        "    .node { fill: #ffffff; stroke: #1d2430; stroke-width: 1.5; }",
        "    .root { fill: #b8860b; stroke: #1d2430; stroke-width: 1.6; }",
        "    .bar { fill: #2b5b84; opacity: 0.85; }",
        "    .title { font-family: Georgia, serif; fill: #1d2430; font-size: 18px; "
        "font-weight: bold; }",
        "    .head { font-family: Georgia, serif; fill: #1d2430; font-size: 14px; "
        "font-weight: bold; }",
        "    .txt { font-family: monospace; fill: #1d2430; font-size: 11px; }",
        "    .inv { font-family: monospace; fill: #ffffff; font-size: 11px; font-weight: bold; }",
        "    .sub { font-family: monospace; fill: #4a5568; font-size: 10.5px; }",
        "    @media (prefers-color-scheme: dark) {",
        "      .svg-bg { fill: #12151c; }",
        "      .panel { fill: #1a1f2b; stroke: #d48a8a; }",
        "      .edge { stroke: #9fb0c8; }",
        "      .node { fill: #252c3b; stroke: #f0eadc; }",
        "      .root { fill: #e0a82e; stroke: #f0eadc; }",
        "      .bar { fill: #63a4ff; }",
        "      .title, .head, .txt { fill: #f0eadc; }",
        "      .inv { fill: #12151c; }",
        "      .sub { fill: #a7b3c6; }",
        "    }",
        "  </style>",
        f'  <rect class="svg-bg" x="0" y="0" width="{width}" height="{height}"/>',
        '  <text class="title" x="480" y="34" text-anchor="middle">'
        "Harmonic &amp; Musical Orders — Euler's Tonnetz (1739) &amp; Monochord Ratios</text>",
        '  <text class="sub" x="480" y="54" text-anchor="middle">'
        "Exact Rational 5-Limit Pitch Lattice (×3/2 Fifths · ×5/4 Major Thirds) &amp; "
        "Gradus Suavitatis Consonance Order</text>",
        # Left Panel: Euler Tonnetz Lattice
        '  <g id="euler-tonnetz">',
        '    <rect class="panel" x="28" y="74" width="520" height="396"/>',
        '    <text class="head" x="288" y="102" text-anchor="middle">'
        "Euler 5-Limit Harmonic Tonnetz (Speculum Musicum)</text>",
        '    <text class="sub" x="288" y="120" text-anchor="middle">'
        "Horizontal = Pure Fifth (3:2) · Up-Right = Major Third (5:4) · "
        "Up-Left = Minor Third (6:5)</text>",
    ]

    # 3 rows of 4 pitch nodes forming classic Tonnetz triangular grid
    rows = [
        [("A", "5/3"), ("E", "5/4"), ("B", "15/8"), ("F#", "45/32")],
        [("F", "4/3"), ("C", "1/1"), ("G", "3/2"), ("D", "9/8")],
        [("Db", "16/15"), ("Ab", "8/5"), ("Eb", "6/5"), ("Bb", "9/5")],
    ]
    coords: dict[tuple[int, int], tuple[float, float]] = {}
    dx = 112.0
    dy = 104.0
    for r_idx, row in enumerate(rows):
        x_shift = (1 - r_idx) * 34.0
        for c_idx, _cell in enumerate(row):
            cx = 112.0 + c_idx * dx + x_shift
            cy = 180.0 + r_idx * dy
            coords[(r_idx, c_idx)] = (cx, cy)

    # Highlight C Major triad (C, E, G) and A Minor triad (A, C, E)
    c_pt = coords[(1, 1)]
    g_pt = coords[(1, 2)]
    e_pt = coords[(0, 1)]
    a_pt = coords[(0, 0)]
    lines.append(
        f'    <polygon class="major-tri" points="{c_pt[0]:.1f},{c_pt[1]:.1f} '
        f'{g_pt[0]:.1f},{g_pt[1]:.1f} {e_pt[0]:.1f},{e_pt[1]:.1f}"/>'
    )
    lines.append(
        f'    <polygon class="minor-tri" points="{a_pt[0]:.1f},{a_pt[1]:.1f} '
        f'{e_pt[0]:.1f},{e_pt[1]:.1f} {c_pt[0]:.1f},{c_pt[1]:.1f}"/>'
    )

    # Grid edges
    for r_idx in range(3):
        for c_idx in range(4):
            x1, y1 = coords[(r_idx, c_idx)]
            if c_idx + 1 < 4:
                x2, y2 = coords[(r_idx, c_idx + 1)]
                lines.append(
                    f'    <line class="edge" x1="{x1:.1f}" y1="{y1:.1f}" '
                    f'x2="{x2:.1f}" y2="{y2:.1f}"/>'
                )
            if r_idx + 1 < 3:
                x2, y2 = coords[(r_idx + 1, c_idx)]
                lines.append(
                    f'    <line class="edge" x1="{x1:.1f}" y1="{y1:.1f}" '
                    f'x2="{x2:.1f}" y2="{y2:.1f}"/>'
                )
                if c_idx + 1 < 4:
                    x3, y3 = coords[(r_idx + 1, c_idx + 1)]
                    lines.append(
                        f'    <line class="edge" x1="{x1:.1f}" y1="{y1:.1f}" '
                        f'x2="{x3:.1f}" y2="{y3:.1f}"/>'
                    )

    # Pitch circles
    for r_idx, row in enumerate(rows):
        for c_idx, (note, ratio_str) in enumerate(row):
            cx, cy = coords[(r_idx, c_idx)]
            is_root = note == "C"
            cls = "root" if is_root else "node"
            tcls = "inv" if is_root else "txt"
            lines.append(f'    <circle class="{cls}" cx="{cx:.1f}" cy="{cy:.1f}" r="24"/>')
            lines.append(
                f'    <text class="{tcls}" x="{cx:.1f}" y="{cy - 2:.1f}" '
                f'text-anchor="middle">{escape(note)}</text>'
            )
            lines.append(
                f'    <text class="sub" x="{cx:.1f}" y="{cy + 12:.1f}" '
                f'text-anchor="middle">{escape(ratio_str)}</text>'
            )

    lines.append(
        '    <text class="sub" x="288" y="446" text-anchor="middle">'
        "Gold △ = C Major (4:5:6 Harmonic) · Blue ▽ = A Minor (10:12:15 Arithmetic)</text>"
    )
    lines.append("  </g>")

    # Right Panel: Monochord Ratios & Euler Gradus Suavitatis
    lines.extend(
        [
            '  <g id="monochord-gradus">',
            '    <rect class="panel" x="568" y="74" width="364" height="396"/>',
            '    <text class="head" x="750" y="102" text-anchor="middle">'
            "Ptolemaic 5-Limit Scale &amp; Euler Gradus</text>",
            '    <text class="sub" x="750" y="120" text-anchor="middle">'
            "String Length = 1/Ratio · Lower Gradus = Higher Consonance</text>",
        ]
    )

    for idx, step in enumerate(PTOLEMAIC_JUST_SCALE):
        y = 148 + idx * 38
        string_len_px = (1.0 / float(step.ratio)) * 185.0
        ratio_txt = f"{step.ratio.numerator}/{step.ratio.denominator}"
        lines.append(
            f'    <text class="txt" x="586" y="{y + 13}">'
            f"{escape(step.name.split('(')[1].rstrip(')')):<3} {ratio_txt:<5}</text>"
        )
        lines.append(
            f'    <rect class="bar" x="668" y="{y}" '
            f'width="{string_len_px:.1f}" height="18" rx="3"/>'
        )
        lines.append(
            f'    <text class="sub" x="862" y="{y + 13}">G={step.euler_gradus}</text>'
        )

    lines.append(
        '    <text class="sub" x="750" y="454" text-anchor="middle">'
        "Syntonic Comma = 81/80 · Pythagorean Comma = 531441/524288</text>"
    )
    lines.append("  </g>")
    lines.append("</svg>")
    return "\n".join(lines) + "\n"
