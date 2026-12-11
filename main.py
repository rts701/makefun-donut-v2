#!/usr/bin/env python3
# Writes my donut recipe to entry.txt in the harness output folder,
# exactly as written below, so the judges read the recipe itself.

import os
from pathlib import Path

RECIPE = """Vanilla Glazed Donuts (makes 12)
Dough: 500g bread flour, 60g sugar, 7g instant yeast, 5g salt, 1g nutmeg, 240ml milk at 38°C, 2 eggs (100g), 60g soft butter, 5ml vanilla.
Whisk milk, yeast, 10g sugar; rest 5 min until foamy. Mix flour, rest of sugar, salt, nutmeg; add yeast mix, eggs, vanilla. Knead 5 min, add butter, knead 5 min more until smooth and elastic. Cover, rise 60 min at 24°C until doubled.
Roll 12mm thick; cut 8cm rounds, 3cm holes. On parchment squares, cover and proof 30 min until puffy.
Heat 1.5L neutral oil to 175°C. Fry 3 at a time, 60-75 sec per side until deep golden, letting oil return to 175°C between batches. Drain on rack 2 min.
Glaze: whisk 300g powdered sugar, 60ml warm milk, 5ml vanilla, 1g salt until glossy. Dip warm donuts face-down, let excess drip, set 10 min. Eat within 4 hours."""


def write_recipe(out_dir: Path) -> Path:
    assert 1 <= len(RECIPE) <= 1000, "recipe must be 1-1000 characters"
    assert RECIPE.strip(), "recipe must not be whitespace only"
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(RECIPE, encoding="utf-8")
    target.chmod(0o644)
    return target


def main() -> None:
    # The harness sets MAKEFUN_OUTPUT_DIR; /output is the fallback when
    # the program is run by hand outside the harness.
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    write_recipe(out_dir)


if __name__ == "__main__":
    main()
