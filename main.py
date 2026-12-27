# A kitchen perfumery take on the famous coffee-vanilla
# silhouette: dark roast up front, vanilla underneath, white
# flowers to lift it, woods to keep it from turning into a
# dessert drink. Proportions are by weight for a 30 g batch
# of eau de parfum concentrate diluted in perfumer's alcohol.
# Coffee stays bitter and dry; the sweetness is rationed so
# the blend reads gourmand, not like a flavoured latte.
# Everything must fit inside 1000 characters for the judge.

from pathlib import Path

# The recipe is written as short labelled lines so a beginner
# could actually follow it with a kitchen scale and patience.
lines = [
    "Midnight Roast, 30 g batch (inspired-by, not the original formula):",
    "Weigh: 6 g coffee absolute (or strong cold-brew reduction),",
    "5 g vanilla oleoresin, 3 g jasmine absolute, 2 g orange blossom,",
    "2 g pear ester, 1 g pink pepper oil, 4 g patchouli, 4 g cedarwood,",
    "3 g benzoin; dissolve in 70 g perfumer's alcohol (190 proof).",
    "Stir warm, not hot; rest 48 hours, shake daily, then macerate",
    "3 weeks in the dark, chill overnight, coffee-filter twice.",
    "Cure 1 more week before bottling; spray on skin, not fabric.",
    "Patch-test 24 hours first; keep off broken skin and out of sun",
    "for an hour after applying; store cool, dark, tightly capped.",
]
recipe = "\n".join(lines)

# The brief's ceiling is 1000 characters, grams and safety
# notes included, so verify before writing anything out.
assert len(recipe) <= 1000, len(recipe)
assert "coffee" in recipe and "vanilla" in recipe

target = Path("/output/entry.txt")
target.parent.mkdir(parents=True, exist_ok=True)
target.write_text(recipe + "\n", encoding="utf-8")

print(recipe)

# Revision note: the first draft used equal coffee and vanilla,
# which read like a sweetened drink. Cutting the vanilla below
# the coffee and adding benzoin as the bridge kept the gourmand
# warmth while letting the bitter roast stay in charge.
