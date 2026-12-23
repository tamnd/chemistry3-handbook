"""S13, Chapter 8, fig:men-two-ways-to-number. The numbers 1 to 18 and the older Roman numbers over the same columns."""

from _s13 import page
from _s13_08_table import Z

from chb.figlib import FULL, figure, ptable, tint

OLD = ["IA", "IIA", "IIIB", "IVB", "VB", "VIB", "VIIB", "VIIIB", "VIIIB", "VIIIB", "IB", "IIB", "IIIA", "IVA", "VA", "VIA", "VIIA", "VIIIA"]
A, B = "#0F6868", "#B45309"


@figure("s13-08-two-ways-to-number", size=(FULL, 2.05), kind="periodic-table",
        alt="An outline of the table without the two rows below. Over each column stands its number from 1 to 18, and over it the older one: IA, IIA, then "
            "IIIB to VIIB, three times VIIIB, IB and IIB, and then IIIA to VIIIA. The columns with an A have one colour, the ones with a B "
            "another.")
def ways(c):
    page(c, FULL, 2.05)
    u, v, x0, top = 0.735, 0.5, 0.18, 3.75
    for s, z in Z.items():
        if 57 <= z <= 71 or 89 <= z <= 103:
            continue
        x, y = x0 + u * (ptable.group(s) - 1), top - v * ptable.period(s)
        c.path([(x, y), (x + u, y), (x + u, y + v), (x, y + v)], closed=True, color="muted", width=0.4, fill=tint(A if OLD[ptable.group(s) - 1].endswith("A") else B, 0.75))
        c.label((x + u / 2, y + v / 2), rf"\smash{{\mathrm{{{s}}}}}\vphantom{{\mathrm{{H}}}}", pos="center", size="footnotesize", tick=True)
    for k, t in enumerate(OLD):
        x = x0 + u * (k + 0.5)
        c.text((x, 4.72), t, size="footnotesize", tick=True, color=A if t.endswith("A") else B)
        c.label((x, 4.1), str(k + 1), pos="center", size="footnotesize", tick=True)
