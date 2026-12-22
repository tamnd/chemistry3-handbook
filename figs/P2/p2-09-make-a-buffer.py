"""P2, Chapter 9, fig:buf-make-a-buffer. Three recipes that end with 10 mmol of each partner in 200 mL."""

from _p2_08 import juice
from _p2_09 import ACID, BASE

from chb.figlib import FULL, figure, tint

HAC, AC = "\\mathrm{CH_3COOH}", "\\mathrm{CH_3COO^-}"
WAYS = (                                               # name, mmol and colour of the two portions of 100 mL
    ("both partners", (HAC, 10, ACID), (AC, 10, BASE)),
    ("acid, and half as much strong base", (HAC, 20, ACID), ("\\mathrm{OH^-}", 10, "#8FA8C9")),
    ("base, and half as much strong acid", (AC, 20, BASE), ("\\mathrm{H_3O^+}", 10, "#D9A08F")),
)


def left(first, second):
    """Acid and base (mmol) after the reaction."""
    have = {first[0]: first[1], second[0]: second[1]}
    a, b, oh, h = (have.get(k, 0) for k in (HAC, AC, "\\mathrm{OH^-}", "\\mathrm{H_3O^+}"))
    return a - oh + h, b + oh - h


assert all(left(x, y) == (10, 10) for _, x, y in WAYS)


@figure("p2-09-make-a-buffer", size=(FULL, 2.7), kind="drawing",
        alt="Three recipes, each with two cups of 100 mL that are poured together. First: 10 mmol of ethanoic acid and 10 "
            "mmol of ethanoate. Second: 20 mmol of ethanoic acid and 10 mmol of hydroxide. Third: 20 mmol of ethanoate and "
            "10 mmol of oxonium. All three arrows lead to one beaker with 10 mmol of each partner in 200 mL.")
def make_a_buffer(c):
    for k, (words, *cups) in enumerate(WAYS):
        x0 = k * 6.2
        c.text((x0 + 2.5, 8.0), words.replace(", and", ",\\\\and") if False else words.split(", ")[0])
        if ", " in words:
            c.text((x0 + 2.5, 7.35), words.split(", ")[1] + "\\strut")
        for m, (name, n, col) in enumerate(cups):
            x = x0 + 0.55 + 2.55 * m
            juice(c, x, 4.4, 1.25, 1.45, tint(col, 0.5))
            c.label((x + 0.62, 4.15), name, pos="below", gap=0, tick=True)
            c.label((x + 0.62, 6.0), f"{n}\\ \\mathrm{{mmol}}", pos="above", gap=0, tick=True)
        c.text((x0 + 2.5, 5.0), "+")
        c.segment((x0 + 2.5, 3.35), (8.7 + (k - 1) * 1.3, 2.35), width=1.0, color="muted", arrow="->")
    juice(c, 7.3, 0.3, 2.8, 1.75, "#C3B4C6", full=0.8)
    c.text((8.7, 0.95), "200 mL", tick=True)
    c.label((10.9, 1.2), f"10\\ \\mathrm{{mmol}}\\ {HAC}", pos="right", gap=0)
    c.label((10.9, 0.45), f"10\\ \\mathrm{{mmol}}\\ {AC}", pos="right", gap=0)
    c.view(-0.2, 17.6, 0.1, 8.4)
