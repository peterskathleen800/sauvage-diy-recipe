import os

# Sauvage at Home: One DIY Recipe — 736 chars.
# Comment-only revision: recipe text and output unchanged.
# Inspired-by formula: bergamot top; Sichuan pepper, lavender and
# star anise heart; ambroxan and vanilla base. Concentrate macerates
# 31 days, then dilutes to a 12% eau de parfum.
RECIPE = (
    "Inspired by Dior Sauvage. In a glass bottle, combine 1.20 g ambroxan "
    "crystals and 0.20 g vanillin crystals with 0.10 g Sichuan pepper oil "
    "(2 drops), 0.30 g lavender oil (6 drops), 0.10 g star anise oil "
    "(2 drops), and 0.50 g furocoumarin-free (FCF) bergamot oil (10 drops). "
    "Cap and swirl; macerate the concentrate for 31 days. Then add 17.60 g "
    "perfumer's alcohol and mix. The 20.00 g batch is 12% fragrance by "
    "weight. Drop counts assume 0.05 g per drop. Weigh each material on a "
    "0.01 g scale. Use oils approved for leave-on fragrance at these "
    "levels. Work with good ventilation and keep flammable alcohol away "
    "from flames and sparks. Store tightly capped in a cool, dark place. "
    "Patch test the diluted perfume for 24 hours before wearing."
)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(RECIPE)
