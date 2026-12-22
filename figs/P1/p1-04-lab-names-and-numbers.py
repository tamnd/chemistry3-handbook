"""P1, Chapter 4, fig:nuc-lab-names-and-numbers. The names that Moseley gave to the places 64 to 73 (the graph of moseley1914,
page 709) and the names of today (ciaaw2026)."""

from _p1_04 import NEG, POS

from chb.figlib import FULL, figure, tint

HIS = {64: "Gd", 65: "Tb", 66: "Ho", 67: "Dy", 68: "Er", 69: "Tm I", 70: "Tm II", 71: "Yb", 72: "Lu", 73: "Ta"}
NOW = {64: "Gd", 65: "Tb", 66: "Dy", 67: "Ho", 68: "Er", 69: "Tm", 70: "Yb", 71: "Lu", 72: "Hf", 73: "Ta"}
SAME = [z for z in HIS if HIS[z] == NOW[z]]
assert SAME == [64, 65, 68, 73] and list(HIS) == list(NOW) == list(range(64, 74))


@figure("p1-04-lab-names-and-numbers", size=(FULL, 1.75), kind="periodic-table",
        alt="Two rows of ten boxes under the numbers 64 to 73. The row of 1914 reads Gd, Tb, Ho, Dy, Er, Tm I, Tm II, Yb, Lu, "
            "Ta. The row of today reads Gd, Tb, Dy, Ho, Er, Tm, Yb, Lu, Hf, Ta. Lines join the same elements: those of Ho "
            "and Dy cross, those of Yb and Lu go one place to the left, and Hf at 72 has no partner above.")
def names(c):
    w = 1.0
    for z in HIS:
        x = (z - 64) * w
        c.text((x, 2.62), str(z), pos="center", gap=0, color="muted")
        for row, y in ((HIS, 2.0), (NOW, 0.2)):
            changed = z not in SAME
            fill = tint(POS, 0.78) if row is NOW and z == 72 else tint(NEG, 0.85) if changed else None
            c.rounded_rect(x - 0.42, y - 0.28, x + 0.42, y + 0.28, 0.06, color="ink", width=0.6, fill=fill)
            c.text((x, y), row[z], pos="center", gap=0, size="footnotesize")
        name = HIS[z].split()[0]
        x1 = (next(k for k, v in NOW.items() if v == name) - 64) * w
        c.segment((x, 1.68), (x1, 0.52), color="muted" if z in SAME else NEG, width=0.8)
    c.text((-0.65, 2.0), "1914", pos="left", gap=0)
    c.text((-0.65, 0.2), "today", pos="left", gap=0)
