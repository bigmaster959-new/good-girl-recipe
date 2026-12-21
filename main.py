# Good Girl, Inspired: A Kitchen Perfumery Recipe (<=1000 characters).
import os

TEXT = """Good Girl, Inspired - 30.00 g batch (20% fragrance)
Weigh cosmetic-grade oils/absolutes on a 0.01 g scale: tuberose 1.10 g,
vanilla 1.00 g, almond 0.90 g, jasmine sambac 0.90 g, tonka bean
0.80 g, coffee 0.70 g, cacao 0.60 g (6.00 g), plus perfumer's
alcohol 24.00 g. Bright tuberose-jasmine leads; coffee-cacao is the
dark middle; almond, tonka and vanilla make the sweet base.
1. Tare a clean dark-glass bottle on the scale. Add vanilla, tonka
bean, almond, cacao and coffee; swirl 30 seconds.
2. Add tuberose and jasmine sambac, then the alcohol slowly. Cap and
shake gently 1 minute until mixed.
3. Label with the date. Macerate/cure 14 days in a cool, dark cupboard,
shaking daily for 7 days, then rest undisturbed. Decant into a clean
spray bottle only after curing.
4. Safety: keep from flames, eyes and children. Never exceed any oil
supplier's skin-use limit. Patch test one spray on the inner elbow,
wait 24 hours, and do not use if red, itchy or burning. External use
only."""


def main() -> None:
    assert TEXT.strip(), "entry must not be blank"
    assert len(TEXT) <= 1000, f"entry is {len(TEXT)} characters, over 1000"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT)
    print(f"[{len(TEXT)} characters]")


if __name__ == "__main__":
    main()
