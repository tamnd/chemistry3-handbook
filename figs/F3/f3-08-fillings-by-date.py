"""F3, Chapter 8, fig:two-fillings-by-date. The mass of the fifteen fillings against the day."""

import datetime

from _f3_08 import AIR, COMPOUNDS, FROM_AIR, MADE, WEIGHINGS, tint

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

START = datetime.date(1893, 11, 27)


def day(d):
    return (datetime.date.fromisoformat(d) - START).days


LIST = [(day(d), g == "air", m) for d, g, e, m in sorted(WEIGHINGS) if not e and d > "1893"]
assert len(LIST) == len(COMPOUNDS) + len(FROM_AIR) == 15
CHANGES = sum(a[1] != b[1] for a, b in zip(LIST, LIST[1:], strict=False))
assert CHANGES == 3 and not LIST[0][1]                          # compounds, air, compounds, air
ELECTRIC = [day(d) for d, g, e, m in WEIGHINGS if e]


@figure("f3-08-fillings-by-date", size=(FULL, 2.0), aspect="auto", kind="graph",
        alt="The masses of fifteen fillings from the end of November 1893 to the first of February 1894. Four fillings from "
            "compounds lie near 2.300 grams, then four from air near 2.310, then four from compounds near 2.299, then three "
            "from air near 2.310.")
def fillings_by_date(c):
    f = ph.Frame(c, (-1, 69), (2.2970, 2.3120))
    a, b = min(ELECTRIC) - 0.7, max(ELECTRIC) + 0.7
    c.polygon([f(a, 2.2975), f(b, 2.2975), f(b, 2.3115), f(a, 2.3115)], fill=tint("muted", 0.85), color=tint("muted", 0.85), width=0.2)
    c.text(f((a + b) / 2, 2.3070), "treated with", pos="center", color="muted", size="footnotesize")
    c.text(f((a + b) / 2, 2.3060), "electricity", pos="center", color="muted", size="footnotesize")
    c.path([f(0, 2.2975), f(68, 2.2975)], width=0.8)
    c.path([f(0, 2.2975), f(0, 2.3118)], width=0.8)
    for y in (2.300, 2.305, 2.310):
        c.path([f(-0.7, y), f(0, y)], width=0.7)
        c.text(f(-0.7, y), f"{y:.3f}", pos="left", gap=3)
    c.text(f(0.8, 2.3117), "mass, g", pos="right", gap=0)
    for d, words in (("1893-12-01", "1 Dec"), ("1893-12-15", "15 Dec"), ("1894-01-01", "1 Jan"), ("1894-01-15", "15 Jan"), ("1894-02-01", "1 Feb")):
        c.tick(f(day(d), 2.2975))
        c.text(f(day(d), 2.2975), words, pos="below", gap=3)
    c.path([f(d, m) for d, _, m in LIST], width=0.5, color="muted")
    for d, air, m in LIST:
        c.point(f(d, m), color=AIR if air else MADE, r=2.4)
    c.text(f(20, 2.3086), "from air", pos="center", color=AIR)
    c.text(f(17, 2.2990), "from compounds", pos="center", color=MADE)
