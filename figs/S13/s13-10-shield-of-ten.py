"""S13, Chapter 10, fig:tre-shield-of-ten. Sodium and chlorine: the same ten electrons between, 11 and 17 plus charges."""

from _s13 import page
from _s13_10 import CLOUD, Z, core, counts, inner, ring

from chb.figlib import FULL, figure, tint

assert counts(Z["Na"]) == [2, 8, 1] and counts(Z["Cl"]) == [2, 8, 7]
assert Z["Na"] - inner(Z["Na"]) == 1 and Z["Cl"] - inner(Z["Cl"]) == 7


@figure("s13-10-shield-of-ten", size=(FULL, 2.35), kind="particles",
        alt="Two shell models. Sodium has 11 plus charges in its nucleus, two shells with ten electrons in a grey zone, and one outer electron: 11 minus 10 "
            "is 1. Chlorine has 17 plus charges, the same grey zone with ten electrons, and seven outer electrons: 17 minus 10 is 7.")
def shield(c):
    page(c, FULL, 2.35)
    for x, s in ((3.0, "Na"), (9.9, "Cl")):
        z, n, y = Z[s], counts(Z[s]), 3.4
        c.circle((x, y), 1.42, color="none", fill=tint(CLOUD, 0.7), width=0)
        for r, k in zip((0.62, 1.18, 1.95), n, strict=True):
            ring(c, x, y, r, k, start=90 if k < 8 else 67.5)
        core(c, x, y, z, 0.35)
        c.label((x, 0.85), rf"\mathrm{{{s}}}\colon\ {z} - {inner(z)} = +{z - inner(z)}", pos="center")
    c.text((6.45, 3.75), "10 electrons", pos="center", size="footnotesize")
    c.text((6.45, 3.35), "between", pos="center", size="footnotesize")
    c.arrow((5.35, 3.55), (4.35, 3.4), color="muted", width=0.8)
    c.arrow((7.55, 3.55), (8.55, 3.4), color="muted", width=0.8)
    c.text((6.45, 0.25), "The rings are a count and not a path.", pos="center", size="footnotesize")
