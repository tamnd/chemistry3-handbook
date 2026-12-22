"""S13, Chapter 10, fig:tre-summary-two-arrows. The page to keep: the table, two walks, and three questions."""

from _s13 import METAL, NONMETAL, page
from _s13_10 import ALONG, DOWN, ROWS, kind

from chb.figlib import FULL, figure, tint

KIND = {"metal": METAL, "nonmetal": NONMETAL, "between": "#86198F"}


@figure("s13-10-summary-two-arrows", size=(FULL, 2.7), kind="periodic-table",
        alt="The main groups of the rows 2 to 5. An arrow along the row says: more plus, the same shell; smaller, dearer, from base to acid. An arrow down the column says: one shell more; "
            "larger, cheaper. Under the table stand the three questions: how much plus, how far, how many electrons between.")
def summary(c):
    page(c, FULL, 2.7)
    w, h, x0, y0 = 0.82, 0.72, 5.3, 5.2
    for n, names in ROWS.items():
        for i, s in enumerate(names):
            x, y = x0 + w * i, y0 - h * (n - 2)
            c.path([(x - w / 2, y - h / 2), (x + w / 2, y - h / 2), (x + w / 2, y + h / 2), (x - w / 2, y + h / 2)], closed=True, color=KIND[kind(s)], width=0.6,
                   fill=tint(KIND[kind(s)], 0.86))
            c.label((x, y), rf"\mathrm{{\vphantom{{Mg}}{s}}}", pos="center")
    c.arrow((x0 - w / 2, 5.95), (x0 + 7.5 * w, 5.95), color=ALONG, width=2.0)
    c.text((x0 + 3.5 * w, 6.45), "more plus, same shell: smaller, dearer, more acid", color=ALONG)
    c.arrow((4.55, y0 + h / 2), (4.55, y0 - 3.5 * h), color=DOWN, width=2.0)
    for i, t in enumerate(("one shell more:", "larger, cheaper,", "more metal")):
        c.text((4.25, 4.75 - 0.5 * i), r"\strut " + t, pos="left", color=DOWN)
    for i, t in enumerate(("How much plus?", "How far away?", "How many between?")):
        x = 2.35 + 4.35 * i
        c.rounded_rect(x - 2.0, 0.6, x + 2.0, 1.5, 0.12, color="#6B7280", width=0.9, fill=tint("#6B7280", 0.9))
        c.text((x, 1.05), f"{i + 1}. {t}", pos="center")
