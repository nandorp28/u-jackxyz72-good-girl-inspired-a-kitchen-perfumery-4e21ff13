"""Good Girl, Inspired: a kitchen perfumery recipe.

Assembles one beginner recipe (<=1000 characters) from structured
ingredient data and writes it to /output/entry.txt.

Only the public Good Girl notes are used as scent notes: almond,
coffee, tuberose, jasmine sambac, tonka bean, cacao and vanilla.
Perfumer's alcohol appears only as a plain, neutral carrier.
"""

import os

# (group label, [(note name, grams), ...]) in the order the scent reads:
# a bright floral heart, a coffee-cacao middle, a sweet base.
GROUPS = [
    ("Bright floral heart", [("tuberose", 2.0), ("jasmine sambac", 1.5)]),
    ("Coffee-cacao middle", [("coffee", 1.0), ("cacao", 1.0)]),
    ("Sweet base", [("almond", 1.5), ("tonka bean", 1.5), ("vanilla", 1.5)]),
]

CARRIER_NAME = "perfumer's alcohol"
CARRIER_GRAMS = 40.0

ALLOWED_NOTES = {
    "almond", "coffee", "tuberose", "jasmine sambac",
    "tonka bean", "cacao", "vanilla",
}


def scent_grams():
    return sum(g for _, items in GROUPS for _, g in items)


def check_formula():
    notes = [name for _, items in GROUPS for name, _ in items]
    assert set(notes) == ALLOWED_NOTES, "must use exactly the public notes"
    assert len(notes) == len(set(notes)), "each note once"
    for _, items in GROUPS:
        for name, grams in items:
            # Every amount must be weighable on a 0.1 g kitchen scale.
            assert grams >= 0.3, f"{name} too small to weigh: {grams} g"
            assert round(grams, 1) == grams, f"{name} not a 0.1 g step"
    total = scent_grams() + CARRIER_GRAMS
    strength = scent_grams() / total * 100
    assert 15 <= strength <= 25, f"scent strength off: {strength:.0f}%"
    return total, strength


def build_recipe():
    total, strength = check_formula()
    lines = [
        f"Good Girl, Inspired - kitchen perfume ({total:.0f} g, "
        f"{strength:.0f}% scent)",
        "Fragrance oils labelled by note; plain perfumer's alcohol is "
        "just the neutral carrier, not a scent note.",
    ]
    for label, items in GROUPS:
        parts = ", ".join(f"{name} {grams:.1f} g" for name, grams in items)
        lines.append(f"{label}: {parts}.")
    lines.append(f"Carrier: {CARRIER_NAME} {CARRIER_GRAMS:.1f} g. "
                 f"Total {total:.1f} g.")
    lines += [
        "1. Put a clean glass jar on a kitchen scale (0.1 g steps). Add "
        "base oils, then coffee and cacao, then florals, taring between "
        "each.",
        "2. Add the alcohol, cap, shake 30 seconds until clear. Keep away "
        "from flames; alcohol is flammable.",
        "3. Macerate sealed in a cool, dark cupboard 14 days: shake gently "
        "daily for the first week, then leave undisturbed.",
        "4. Patch test: dab a drop inside your elbow, wait 24 hours; use "
        "only if no redness or itching. Avoid eyes and broken skin; never "
        "ingest. Label, date, store away from children.",
        "Bright florals first, coffee-cacao warmth behind, sweet "
        "almond-tonka-vanilla dry-down.",
    ]
    return "\n".join(lines)


def main():
    text = build_recipe()
    assert 1 <= len(text) <= 1000, f"entry is {len(text)} characters"
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
