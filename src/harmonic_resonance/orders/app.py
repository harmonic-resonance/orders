"""CLI entrypoint for querying harmonic-resonance/orders tuning, modal, and groove engines."""

from __future__ import annotations

import argparse
import json
from dataclasses import asdict
from fractions import Fraction
from pathlib import Path

from .catalog import load_shelf
from .harvester import plan_harvest
from .parametric import (
    FUX_SPECIES,
    GREGORIAN_MODES,
    HORNBOSTEL_SACHS_CLASSES,
    PTOLEMAIC_JUST_SCALE,
    euclidean_rhythm,
    gradus_suavitatis,
    pythagorean_scale,
    render_tonnetz_and_tuning_svg,
    tonality_diamond,
)

__all__ = ["build_parser", "run"]


def build_parser() -> argparse.ArgumentParser:
    """Create the argument parser for the ``harmonic-orders`` CLI.

    Returns:
        Configured :class:`argparse.ArgumentParser`.
    """
    parser = argparse.ArgumentParser(
        prog="harmonic-orders",
        description=(
            "Harmonic & Musical Orders shelf, exact tuning lattices, modes, and Euclidean grooves."
        ),
    )
    sub = parser.add_subparsers(dest="command", required=False)

    p_sum = sub.add_parser("summary", help="Show shelf coverage metrics.")
    p_sum.add_argument("--json", action="store_true", dest="as_json", help="Emit JSON output.")

    p_shelf = sub.add_parser("shelf", help="List cataloged musical order treatises.")
    p_shelf.add_argument("--pillar", default=None, help="Filter by pillar key.")
    p_shelf.add_argument("--json", action="store_true", dest="as_json", help="Emit JSON output.")

    p_scale = sub.add_parser("scale", help="Display exact Pythagorean or Ptolemaic 5-limit scale.")
    p_scale.add_argument(
        "system",
        choices=("pythagorean", "ptolemaic"),
        default="ptolemaic",
        nargs="?",
        help="Tuning system.",
    )
    p_scale.add_argument("--json", action="store_true", dest="as_json", help="Emit JSON output.")

    p_grad = sub.add_parser("gradus", help="Compute Euler's Gradus Suavitatis for a ratio p/q.")
    p_grad.add_argument("ratio", help="Rational interval string such as 3/2 or 5/4.")

    p_diam = sub.add_parser("diamond", help="Generate Harry Partch odd-limit Tonality Diamond.")
    p_diam.add_argument("--limit", type=int, default=11, help="Odd limit (e.g. 5, 7, 11).")
    p_diam.add_argument("--json", action="store_true", dest="as_json", help="Emit JSON output.")

    p_modes = sub.add_parser("modes", help="Show the Eight Gregorian Church Modes.")
    p_modes.add_argument("--json", action="store_true", dest="as_json", help="Emit JSON output.")

    p_fux = sub.add_parser("counterpoint", help="Show Fux's Five Species of strict counterpoint.")
    p_fux.add_argument("--json", action="store_true", dest="as_json", help="Emit JSON output.")

    p_euclid = sub.add_parser("rhythm", help="Generate a Euclidean rhythm E(pulses, steps).")
    p_euclid.add_argument("pulses", type=int, help="Number of onsets.")
    p_euclid.add_argument("steps", type=int, help="Total cyclic steps.")
    p_euclid.add_argument("--json", action="store_true", dest="as_json", help="Emit JSON output.")

    p_org = sub.add_parser("organology", help="Show Hornbostel–Sachs instrument classification.")
    p_org.add_argument("--json", action="store_true", dest="as_json", help="Emit JSON output.")

    p_plan = sub.add_parser("harvest-plan", help="Show rights-cleared public-domain harvest plan.")
    p_plan.add_argument("--slug", default=None, help="Filter by work slug.")
    p_plan.add_argument("--json", action="store_true", dest="as_json", help="Emit JSON output.")

    p_svg = sub.add_parser("render-svg", help="Render the Euler Tonnetz & Monochord SVG plate.")
    p_svg.add_argument("--out", type=Path, required=True, help="Output SVG file path.")

    return parser


def run(argv: list[str] | None = None) -> int:
    """Execute the ``harmonic-orders`` CLI command.

    Args:
        argv: Optional command-line arguments list.

    Returns:
        POSIX exit status code (``0`` on success).
    """
    parser = build_parser()
    args = parser.parse_args(argv)
    command = args.command or "summary"
    shelf = load_shelf()

    if command == "summary":
        payload = shelf.summary()
        if getattr(args, "as_json", False):
            print(json.dumps(payload, indent=2))
        else:
            print(f"{shelf.imprint.title} ({shelf.imprint.org}/{shelf.imprint.repo})")
            print(
                f"Works: {payload['work_count']} | Plates: {payload['plate_count']} | "
                f"Harvestable: {payload['harvestable_count']}"
            )
            for key, count in payload["pillar_counts"].items():
                print(f"  - {key}: {count}")
        return 0

    if command == "shelf":
        works = shelf.by_pillar(args.pillar) if args.pillar else shelf.works
        if args.as_json:
            print(json.dumps([w.to_dict() for w in works], indent=2))
        else:
            for work in works:
                print(f"[{work.stage}] {work.slug} ({work.year}) — {work.title} [{work.author}]")
        return 0

    if command == "scale":
        steps = pythagorean_scale() if args.system == "pythagorean" else PTOLEMAIC_JUST_SCALE
        if args.as_json:
            print(json.dumps([s.to_dict() for s in steps], indent=2))
        else:
            for step in steps:
                print(
                    f"{step.degree}. {step.name}: {step.ratio} "
                    f"({step.cents:.2f} cents, G={step.euler_gradus})"
                )
        return 0

    if command == "gradus":
        ratio = Fraction(args.ratio)
        print(f"G({ratio.numerator}/{ratio.denominator}) = {gradus_suavitatis(ratio)}")
        return 0

    if command == "diamond":
        matrix = tonality_diamond(args.limit)
        serialized = [[f"{cell.numerator}/{cell.denominator}" for cell in row] for row in matrix]
        if args.as_json:
            print(json.dumps({"odd_limit": args.limit, "matrix": serialized}, indent=2))
        else:
            for row in serialized:
                print("  ".join(f"{val:>5}" for val in row))
        return 0

    if command == "modes":
        if args.as_json:
            print(json.dumps([asdict(m) for m in GREGORIAN_MODES], indent=2))
        else:
            for mode in GREGORIAN_MODES:
                print(
                    f"Mode {mode.number} ({mode.name}): Final={mode.final}, "
                    f"Tenor={mode.tenor}, Ambitus={mode.ambitus}"
                )
        return 0

    if command == "counterpoint":
        if args.as_json:
            print(json.dumps([asdict(sp) for sp in FUX_SPECIES], indent=2))
        else:
            for spec in FUX_SPECIES:
                print(f"Species {spec.species} ({spec.ratio_to_cantus}): {spec.name}")
        return 0

    if command == "rhythm":
        pattern = euclidean_rhythm(args.pulses, args.steps)
        glyph = "".join("x" if bit else "." for bit in pattern)
        if args.as_json:
            print(
                json.dumps(
                    {
                        "pulses": args.pulses,
                        "steps": args.steps,
                        "pattern": list(pattern),
                        "notation": glyph,
                    },
                    indent=2,
                )
            )
        else:
            print(f"E({args.pulses},{args.steps}) = {glyph}")
        return 0

    if command == "organology":
        if args.as_json:
            print(json.dumps([asdict(cls) for cls in HORNBOSTEL_SACHS_CLASSES], indent=2))
        else:
            for cls in HORNBOSTEL_SACHS_CLASSES:
                print(f"{cls.code} {cls.name}: {cls.vibrating_medium}")
        return 0

    if command == "harvest-plan":
        plan = plan_harvest(slug=args.slug)
        if args.as_json:
            print(json.dumps(plan, indent=2))
        else:
            for item in plan:
                print(f"{item['slug']} ({item['rights_status']}): {len(item['urls'])} archive URLs")
        return 0

    if command == "render-svg":
        svg_text = render_tonnetz_and_tuning_svg()
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(svg_text, encoding="utf-8")
        print(f"Wrote {args.out}")
        return 0

    return 1
