"""I2, Chapter 7, fig:hmp-cell. One cell of magnesium chromite, built in three steps."""

import math

from _i2_07 import GREY, HUE, LIGAND, SPINEL, np, page, say, seen, spinel, tint
from chb.figlib import FULL, figure


@figure("i2-07-spinel-cell", size=(FULL, 2.95), aspect="auto", kind="crystal",
        alt="Three cubes of the same size. In the first only magnesium: on the corners, on the faces and four inside. In the second chromium is added, sixteen of them, all inside. In the third the thirty-two oxygen ions are added, with sticks to the "
            "metals. Under the cubes: 8 magnesium, 16 chromium, 32 oxygen.")
def spinel_cell(c):
    page(c, FULL, 2.95)
    cell = spinel()
    mg = [tuple(a + b for a, b in zip(p, s, strict=True)) for p in cell["Mg"] for s in np.ndindex(2, 2, 2)]
    held = {"Mg": [p for p in mg if max(p) <= 1], "Cr": cell["Cr"], "O": cell["O"]}
    edge = SPINEL["edge"]
    for k, kinds in enumerate((("Mg",), ("Mg", "Cr"), ("Mg", "Cr", "O"))):
        x0, parts = 2.25 + 4.5 * k, []

        def at(p, x0=x0):
            x, y, z = seen([a - 0.5 for a in p], 24, 14)
            return (x0 + 3.05 * x, 4.3 + 3.05 * y), z
        for p in np.ndindex(2, 2, 2):
            for j in range(3):
                if p[j] == 0:
                    q = tuple(1 if i == j else a for i, a in enumerate(p))
                    (a, u), (b, v) = at(p), at(q)
                    parts.append(((u + v) / 2 - 0.05, lambda a=a, b=b: c.segment(a, b, color="muted", width=0.8)))
        for kind in kinds:
            for p in held[kind]:
                o, z = at(p)
                hue, r = {"Mg": (GREY, 0.17), "Cr": (HUE["Cr"], 0.15), "O": (LIGAND["O"], 0.095)}[kind]
                parts.append((z, lambda o=o, r=r, hue=hue, z=z: c.circle(o, r, fill=tint(hue, 0.25 if z > 0 else 0.6), color=hue, width=0.8)))
                if kind == "O":
                    for m in ("Mg", "Cr"):
                        for q in held[m]:
                            if edge * math.dist(p, q) < 205:
                                a, u = at(q)
                                parts.append(((z + u) / 2 - 0.02, lambda a=a, o=o, m=m: c.segment(a, o, color=GREY if m == "Mg" else HUE["Cr"], width=1.5 if m == "Mg" else 0.8)))
        for _, draw in sorted(parts, key=lambda q: q[0]):
            draw()
        say(c, x0, 1.25, ("magnesium: 8", "with chromium: 16", "with oxygen: 32")[k], bold=True)
    for x, hue, r, words in ((2.6, GREY, 0.17, "magnesium, four oxygen near"), (7.35, HUE["Cr"], 0.15, "chromium, six oxygen near"), (11.6, LIGAND["O"], 0.1, "oxygen")):
        c.circle((x - 1.95 if x < 11 else x, 0.5), r, fill=tint(hue, 0.25), color=hue, width=0.8)
        say(c, x - 1.65 if x < 11 else x + 0.25, 0.5, words, pos="right", small=True)
