"""Fabric Care Guide — washing, drying and ironing advice per fabric.

A built-in fabric database with wash temperature, cycle, drying,
ironing heat, shrinkage risk and lifespan tips. Also builds a combined
care plan for a mixed-fabric garment (most delicate fabric wins).
"""
from dataclasses import dataclass


@dataclass
class Fabric:
    name: str
    wash_temp_c: int
    cycle: str
    dry: str
    iron: str
    bleach_ok: bool
    shrinkage_pct: float
    delicate: int  # 1 sturdy .. 5 most delicate
    tip: str


FABRICS = {f.name: f for f in [
    Fabric("cotton", 40, "normal", "tumble medium", "hot (200C)", True, 3.0, 1,
           "Wash darks inside-out to prevent fading."),
    Fabric("linen", 40, "gentle", "line dry", "hot while damp (230C)", True, 4.0, 2,
           "Embrace natural wrinkles; iron slightly damp for a crisp finish."),
    Fabric("wool", 30, "wool/hand", "flat dry", "low with steam (150C)", False, 5.0, 4,
           "Never wring; reshape while damp and dry flat away from heat."),
    Fabric("silk", 30, "hand wash", "line dry in shade", "low, reverse side (110C)", False, 2.0, 5,
           "Use pH-neutral detergent; keep away from perfume and deodorant."),
    Fabric("denim", 30, "normal, inside-out", "line dry", "medium (180C)", False, 2.5, 1,
           "Wash rarely and cold to preserve indigo colour."),
    Fabric("polyester", 40, "normal", "tumble low", "low (110C)", True, 0.5, 1,
           "Melts under high heat — keep iron low and away from direct flame."),
    Fabric("rayon", 30, "gentle", "line dry", "medium, reverse (150C)", False, 6.0, 4,
           "Weakens when wet; handle gently and never tumble dry."),
    Fabric("cashmere", 30, "hand wash", "flat dry", "low with cloth (110C)", False, 3.0, 5,
           "Rest 24 hours between wears; fold, never hang."),
    Fabric("leather", 0, "do not wash", "air dry", "do not iron", False, 0.0, 5,
           "Wipe with a damp cloth and condition every 3-6 months."),
    Fabric("nylon", 40, "gentle", "tumble low", "low (110C)", False, 1.0, 2,
           "Wash with similar colours; nylon absorbs dye from other garments."),
]}


def care_plan(fabric_names: list[str]) -> dict:
    fabrics = [FABRICS[n.lower()] for n in fabric_names]
    strictest = max(fabrics, key=lambda f: f.delicate)
    washable = [f for f in fabrics if f.wash_temp_c > 0]
    return {
        "fabrics": [f.name for f in fabrics],
        "wash_temp_c": min((f.wash_temp_c for f in washable), default=0),
        "cycle": strictest.cycle,
        "dry": strictest.dry,
        "iron": strictest.iron,
        "bleach_ok": all(f.bleach_ok for f in fabrics),
        "max_shrinkage_pct": max(f.shrinkage_pct for f in fabrics),
        "governed_by": strictest.name,
    }


def expected_shrinkage_cm(length_cm: float, fabric: str) -> float:
    return round(length_cm * FABRICS[fabric.lower()].shrinkage_pct / 100, 2)


if __name__ == "__main__":
    print("=== Fabric Care Guide ===")
    for name in ("silk", "denim", "cashmere"):
        f = FABRICS[name]
        print(f"\n{f.name.title()}: wash {f.wash_temp_c}C ({f.cycle}), {f.dry}, "
              f"iron {f.iron}, bleach {'ok' if f.bleach_ok else 'no'}")
        print(f"  Tip: {f.tip}")
    print("\nCombined care plan for a silk-cotton blouse:")
    plan = care_plan(["silk", "cotton"])
    for key, value in plan.items():
        print(f"  {key}: {value}")
    print("\nShrinkage estimate for a 70 cm garment:")
    for name in ("rayon", "wool", "polyester"):
        print(f"  {name:10s} may shrink {expected_shrinkage_cm(70, name)} cm on first wash")
    sturdy = sorted(FABRICS.values(), key=lambda f: f.delicate)
    print("\nFabrics from sturdiest to most delicate:",
          ", ".join(f.name for f in sturdy))
