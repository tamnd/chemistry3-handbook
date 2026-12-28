"""P8, Chapter 9: bags on a ladder of sizes, each with its wall to scale."""

from _p8_09 import EDGE, FULL, HEAD, WATER, figure, layers, page, says, tint, words

BAGS = ((12.5, "25 nm"), (50, "100 nm"), (500, "1 µm"), (4000, "8 µm, as wide as a red cell"))
RATIO = [layers(r)[0] / layers(r)[1] for r, _ in BAGS]
assert [round(v, 2) for v in RATIO] == [2.16, 1.18, 1.02, 1.0]


@figure("p8-09-size-of-bags", size=(FULL, 2.55), kind="drawing",
        alt="Four rings of the same drawn size with walls to scale. For a bag of 25 nanometres the wall is a third of the radius, and the outer layer has 2.16 "
            "molecules for each one inside. For 100 nanometres it is 1.18, for 1 micrometre 1.02, for 8 micrometres 1.002.")
def sizes(c):
    page(c, FULL, 2.55)
    words(c, 6.7, 6.05, "Four bags, each magnified until it fills its place. The wall is 4 nm in all four.")
    for k, ((r, t), q) in enumerate(zip(BAGS, RATIO, strict=True)):
        x, y, s = 1.8 + 3.3 * k, 3.95, 1.35
        c.circle((x, y), s, color=HEAD, width=1.0, fill=tint("#D9A514", 0.35))
        c.circle((x, y), max(0.0, s * (1 - 4 / r)), color=HEAD, width=1.0 if k < 2 else 0.4, fill=tint(WATER, 0.75))
        c.circle((x, y), s * (1 - 2 / r), color=HEAD, width=0.5, dash="dotted") if k < 2 else None
        words(c, x, 2.2, t.split(",")[0])
        if "," in t:
            words(c, x, y, ["as wide as", "a red cell"], colour=EDGE)
        words(c, x, 1.35, f"{q:.3f}" if k == 3 else f"{q:.2f}", colour=HEAD)
    words(c, 6.7, 0.75, "molecules in the outer layer for each one in the inner layer", colour=HEAD)
    says(c, 13.2, 0.22, "computed")
