"""I2, Chapter 2, fig:lig-name-colours. The name of the ion in Reinecke's salt, cut into parts, and the same parts in the drawing."""

from _i2_02 import atom, bond, letter, number, page, panel, tint
from _i2_complex import SIX, hashed, wedge

from chb.figlib import FULL, figure

HUES = {"a": "#7C3AED", "b": "#A16207", "c": "#2563EB", "d": "#334155", "e": "#B91C1C"}
PARTS = (("trans-", None, 1.02), ("diammine", "a", 1.75), ("tetrakis(thiocyanato-", "b", 3.72), (r"$\kappa$N", "c", 0.62), (")", None, 0.2),
         ("chromate", "d", 1.72), ("(III)", "e", 0.82))
SAYS = (("a", "two ammonia, across from each other"), ("b", "four thiocyanate ions"), ("c", "the nitrogen holds"),
        ("d", "chromium, in a negative ion"), ("e", "it counts as 3+"))


@figure("i2-02-name-with-colours", size=(FULL, 3.3), aspect="auto", kind="structure",
        alt="Above, the name trans-diamminetetrakis(thiocyanato-kappa-N)chromate(III), cut into five coloured parts with the letters a to e. Below, chromium "
            "with ammonia above and below, letter a, and four straight groups of nitrogen, carbon and sulfur, letter b, held by their nitrogen, letter "
            "c. A list tells what each part of the name says.")
def name_with_colours(c):
    page(c, FULL, 3.3)
    x = (13.46 - sum(w for *_, w in PARTS)) / 2
    for word, key, wide in PARTS:
        if key:
            c.rounded_rect(x + 0.03, 7.25, x + wide - 0.03, 7.85, 0.08, color=HUES[key], width=0.9, fill=tint(HUES[key], 0.85))
            number(c, (x + wide / 2, 6.95), key, colour=HUES[key])
        c.text((x + wide / 2, 7.55), r"\strut " + (r"\textit{trans}-" if word == "trans-" else word), gap=0)
        x += wide
    panel(c, 0.1, 0.15, 7.3, 6.5)
    o, s = (3.7, 3.25), 1.22
    at = [(o[0] + s * u, o[1] + s * v) for u, v in SIX]
    for k in (0, 1):
        bond(c, o, at[k], 0.36, 0.36)
        atom(c, at[k], "NH3", "N", r=0.36)
        number(c, (at[k][0] - 0.62, at[k][1]), "a", colour=HUES["a"])
    for k in (4, 5, 2, 3):
        (hashed if k > 3 else wedge)(c, o, at[k], 0.36, 0.25)
        u = ((at[k][0] - o[0]) / s, (at[k][1] - o[1]) / s)
        q, r = ((o[0] + t * u[0], o[1] + t * u[1]) for t in (2.02, 2.85))
        bond(c, at[k], q, 0.26, 0.17, order=2, gap=0.05)
        bond(c, q, r, 0.17, 0.17, order=2, gap=0.05)
        atom(c, at[k], "N", r=0.25)
        letter(c, q, "C", "C")
        letter(c, r, "S", "S")
    number(c, (at[3][0] - 0.05, at[3][1] - 0.48), "c", colour=HUES["c"])
    number(c, (o[0] + 2.02 * SIX[3][0], o[1] + 2.02 * SIX[3][1] - 0.45), "b", colour=HUES["b"])
    c.circle(o, 0.36, fill=tint(HUES["d"], 0.72), color=HUES["d"], width=1.2)
    c.label(o, r"\mathrm{Cr}", pos="center", size="footnotesize", tick=True, gap=0)
    for k, (key, words) in enumerate(SAYS):
        y = 5.6 - 1.05 * k
        number(c, (7.75, y), key, colour=HUES[key])
        c.text((8.05, y), r"\strut " + words, pos="right", gap=0, size="footnotesize")
