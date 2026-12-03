"""Classic musical, tuning, modal, counterpoint, rhythmic, and organological orders."""

from __future__ import annotations

from .catalog import (
    DEFAULT_SHELF_PATH,
    DrawingPlateSpec,
    ImprintMeta,
    OrderWork,
    PillarSpec,
    ShelfCatalog,
    load_shelf,
)
from .harvester import MirrorRecord, harvest_work, load_provenance, plan_harvest
from .parametric import (
    FUX_SPECIES,
    GREGORIAN_MODES,
    HORNBOSTEL_SACHS_CLASSES,
    PTOLEMAIC_JUST_SCALE,
    PYTHAGOREAN_COMMA,
    SYNTONIC_COMMA,
    FuxSpeciesSpec,
    GregorianModeSpec,
    InstrumentClassSpec,
    ScaleStep,
    cents_from_ratio,
    euclidean_rhythm,
    gradus_suavitatis,
    octave_reduce,
    pythagorean_scale,
    render_tonnetz_and_tuning_svg,
    tonality_diamond,
)

__version__ = "0.1.0"

__all__ = [
    "DEFAULT_SHELF_PATH",
    "FUX_SPECIES",
    "GREGORIAN_MODES",
    "HORNBOSTEL_SACHS_CLASSES",
    "PTOLEMAIC_JUST_SCALE",
    "PYTHAGOREAN_COMMA",
    "SYNTONIC_COMMA",
    "DrawingPlateSpec",
    "FuxSpeciesSpec",
    "GregorianModeSpec",
    "ImprintMeta",
    "InstrumentClassSpec",
    "MirrorRecord",
    "OrderWork",
    "PillarSpec",
    "ScaleStep",
    "ShelfCatalog",
    "__version__",
    "cents_from_ratio",
    "euclidean_rhythm",
    "gradus_suavitatis",
    "harvest_work",
    "load_provenance",
    "load_shelf",
    "octave_reduce",
    "plan_harvest",
    "pythagorean_scale",
    "render_tonnetz_and_tuning_svg",
    "tonality_diamond",
]
