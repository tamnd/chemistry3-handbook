"""S15, Chapter 9, fig:mlr-label-to-moles. The label in milligrams and in millimoles, each in its own order. The still twin of
interactive/label-to-moles."""

from _s15 import GREY, MARK, page
from _s15_09 import DOT, LABEL, MMOL, words

from chb.figlib import FULL, figure, tint

LEFT = sorted(LABEL, key=lambda r: -r[3])
RIGHT = sorted(LABEL, key=lambda r: -MMOL[r[0]])
assert [r[0] for r in RIGHT] == ["HCO3", "Ca", "Na", "Mg", "Cl", "SO4", "K"]
assert [r[0] for r in LEFT].index("SO4") == 2


@figure("s15-09-label-to-moles", size=(FULL, 3.0), kind="graph",
        alt="Two lists with bars. Left, by mass in mg: " + ", ".join(f"{r[2]} {r[3]}" for r in LEFT) + ". Right, by number in mmol: "
            + ", ".join(f"{r[2]} {MMOL[r[0]]:.2f}" for r in RIGHT) + ". A line joins each ion on the left with the same ion on the right. The line of sulfate falls from the third place to the sixth.")
def f(c):
    page(c, FULL, 3.0)
    y0, step = 6.3, 0.92
    words(c, 2.9, 7.25, "milligrams in 1 litre")
    words(c, 10.4, 7.25, "millimoles in 1 litre")
    for k, (key, sign, _, mg, _, _) in enumerate(LEFT):
        y, j = y0 - step * k, [r[0] for r in RIGHT].index(key)
        hot = key in ("SO4", "Na")
        c.label((0.8, y), sign, pos="center")
        c.rounded_rect(1.6, y - 0.24, 1.6 + 2.7 * mg / 244, y + 0.24, 0.01, width=0.8, fill=tint(DOT if key == "SO4" else MARK if hot else GREY, 0.55))
        words(c, 1.72 + 2.7 * mg / 244, y, str(mg), pos="right", gap=0)
        c.arrow((5.25, y), (7.0, y0 - step * j), color=DOT if key == "SO4" else MARK if hot else "muted", width=1.6 if hot else 0.8)
    for k, (key, sign, _, _, _, _) in enumerate(RIGHT):
        y, n = y0 - step * k, MMOL[key]
        c.label((7.8, y), sign, pos="center")
        c.rounded_rect(8.6, y - 0.24, 8.6 + 3.2 * n / 4, y + 0.24, 0.01, width=0.8, fill=tint(DOT if key == "SO4" else MARK if key == "Na" else GREY, 0.55))
        words(c, 8.72 + 3.2 * n / 4, y, f"{n:.2f}", pos="right", gap=0)
