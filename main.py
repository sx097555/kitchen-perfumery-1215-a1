"""Kitchen Perfumery entry: inspired-by La Vie Est Belle DIY recipe."""
import os

ENTRY = """Kitchen Perfumery: Inspired-by La Vie Est Belle (100g, original blend from public notes only)
Ingredients: perfumer's alcohol (95%) 72g; distilled water 3g; pear fragrance oil 4g; blackcurrant bud absolute 2g; iris butter 3g; jasmine absolute 3g; orange blossom absolute 2g; praline accord oil 4g; vanilla absolute 3g; patchouli essential oil 2g; tonka bean absolute 2g. Total 100g.
Method: 1) In a clean glass bottle on a kitchen scale, add alcohol. Stir in patchouli, tonka bean, vanilla and praline until dissolved. 2) Add iris, jasmine and orange blossom; swirl 1 minute. 3) Add blackcurrant and pear last for a bright top, then water; cap and shake 30 seconds. 4) Macerate in a cool dark cupboard 14 days, shaking gently daily; rest 48 hours, then filter through a coffee filter into a spray bottle. Label with date.
Safety: patch-test a drop inside your elbow and wait 24 hours; do not use if redness or itching appears."""


def main():
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(f"\n[{len(ENTRY)} chars]")


if __name__ == "__main__":
    main()
