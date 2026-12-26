"""T3, Chapter 3, fig:cta-river. Three steps, each with the heap that belongs to one kilogram of the last product."""

from _t3 import GONE, GREY, MASS, arrow, block, heap, page, ruler, says, tint, words

from chb.figlib import figure

STEPS = ((2.0, 1.5), (5.0, 1.2), (3.0, 1.0))                        # E of the step alone, and what it makes for 1 kg at the end: our
BINS = [e * m for e, m in STEPS]
FRESH = [m * (1 + e) - (STEPS[i - 1][1] if i else 0) for i, (e, m) in enumerate(STEPS)]
assert [round(b, 1) for b in BINS] == [3.0, 6.0, 3.0] and [round(f, 1) for f in FRESH] == [4.5, 5.7, 2.8] and round(sum(FRESH) - sum(BINS), 6) == 1


@figure("t3-03-route-as-a-river", size=(5.3, 3.2), kind="drawing",
        alt="Three boxes in a row, step 1, step 2 and step 3. From above 4.5, 5.7 and 2.8 kilograms of fresh reagents go in. From box to box go 1.5 and 1.2 kilograms, and at the end 1 kilogram leaves. Below hang three heaps of 3, 6 and 3 kilograms.")
def river(c):
    page(c, 5.3, 3.2)
    a, one = 0.32, 0.5
    for i, x in enumerate((2.0, 6.3, 10.6)):
        c.rounded_rect(x - 0.9, 4.7, x + 0.9, 5.7, 0.12, color="ink", width=1.1, fill=tint(GREY, 0.92))
        words(c, x, 5.2, f"step {i + 1}")
        arrow(c, [(x, 6.9), (x, 5.7)])
        words(c, x, 7.2, f"fresh {FRESH[i]:.1f} kg", colour=MASS)
        arrow(c, [(x, 4.7), (x, 3.55)], "gone")
        e, m = STEPS[i]
        heap(c, x, 1.75, BINS[i], one, a)
        words(c, x, 1.35, f"${e:.0f} \\times {m:.1f} = {BINS[i]:.1f}$ kg", colour=GONE)
        arrow(c, [(x + 0.9, 5.2), (x + 1.55, 5.2)])
        r, top = block(c, x + 1.7, 5.2 - a, m, one, a, cols=2)
        words(c, x + 1.7 + a, top + 0.28, f"{m:.1f} kg", colour=MASS)
        if i < 2:
            arrow(c, [(x + 2.55, 5.2), (x + 3.4, 5.2)])
    ruler(c, 0.3, 0.25, "0.5 kg", a)
    says(c, 13.2, 0.4, "our round numbers")
