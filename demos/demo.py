"""Demonstrate harmonic-resonance/orders tuning, Tonnetz, modes, rhythms, and SVG export."""

from __future__ import annotations

import json
from pathlib import Path

from harmonic_resonance.orders import (
    PTOLEMAIC_JUST_SCALE,
    euclidean_rhythm,
    load_shelf,
    render_tonnetz_and_tuning_svg,
    tonality_diamond,
)


def main() -> None:
    """Run the musical orders demonstration and generate the Euler Tonnetz SVG plate."""
    shelf = load_shelf()
    print("=== Harmonic Resonance Orders Shelf Summary ===")
    print(json.dumps(shelf.summary(), indent=2))

    print("\n=== Ptolemaic / Zarlino 5-Limit Scale & Euler Gradus ===")
    for step in PTOLEMAIC_JUST_SCALE:
        print(f"  {step.name}: {step.ratio} ({step.cents:.2f}c, G={step.euler_gradus})")

    print("\n=== Euclidean Groove Cycles ===")
    for label, k, n in (("Tresillo", 3, 8), ("Cinquillo", 5, 8), ("Bossa Nova", 5, 16)):
        bits = "".join("x" if b else "." for b in euclidean_rhythm(k, n))
        print(f"  {label} E({k},{n}) = {bits}")

    diamond_5 = tonality_diamond(5)
    print(f"\n=== 5-Limit Tonality Diamond ({len(diamond_5)}x{len(diamond_5)}) ===")
    for row in diamond_5:
        print("  " + "  ".join(f"{c.numerator}/{c.denominator}" for c in row))

    repo_root = Path(__file__).resolve().parents[1]
    svg_path = repo_root / "docsrc" / "_static" / "images" / "euler_tonnetz_orders.svg"
    svg_path.parent.mkdir(parents=True, exist_ok=True)
    svg_path.write_text(render_tonnetz_and_tuning_svg(), encoding="utf-8")
    print(f"\nGenerated Tonnetz SVG plate: {svg_path}")


if __name__ == "__main__":
    main()
