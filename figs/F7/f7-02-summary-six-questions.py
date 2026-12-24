"""F7, Chapter 2, fig:knd-summary. The path of the six questions in one row, with a molecule at each end."""

from _f7 import page
from _f7_02 import Z, allene, box_name, ethane, lying, only_centre, read, show

from chb.figlib import FULL, figure

STATIONS = [("line?", [("Doh", read("carbon-dioxide"), (50, 14), 0.36), ("Cov", read("hydrogen-cyanide"), (50, 14), 0.42)]),
            ("cube?", [("Td", read("methane"), (24, 18), 0.46), ("Oh", read("sulfur-hexafluoride"), (24, 18), 0.32)]),
            ("no axis?", [("Cs", read("methanol"), (60, 12), 0.42), ("Ci", only_centre(), (30, 12), 0.27)]),
            ("across?", []),
            ("mirror\nacross?", [("D3h", read("boron-trifluoride"), (18, 26), 0.4), ("C2h", read("e-1-2-dichloroethene", Z), (0, 50), 0.3)]),
            ("mirror\nalong?", [("D2d", lying(allene()), (30, 24), 0.3), ("C3v", read("ammonia"), (90, 18), 0.52)]),
            ("only\nturns", [("D3", lying(ethane(25)), (28, 14), 0.38), ("C2", read("hydrogen-peroxide"), (20, 14), 0.46)])]


@figure("f7-02-summary-six-questions", size=(FULL, 2.6), kind="drawing",
        alt="A line with seven stations from left to right. 1, line: carbon dioxide and hydrogen cyanide. 2, cube: methane and sulfur hexafluoride. 3, no axis: methanol and a chain with a centre. 4, axes across: yes is the letter D, the upper row, no is the letter C, the lower row. 5, mirror across: boron trifluoride and dichloroethene. 6, mirror along: allene and ammonia. At the end, only turns: twisted ethane and hydrogen peroxide.")
def row(c):
    page(c, FULL, 2.6)
    y0, step = 5.0, 1.9
    c.arrow((0.35, y0), (12.95, y0), width=1.4)
    for k, (words, ends) in enumerate(STATIONS):
        x = 1.0 + step * k
        if k < 6:
            c.circle((x, y0), 0.27, color="ink", fill="white", width=1.2)
            c.label((x, y0), str(k + 1), pos="center")
        lines = words.split("\n")
        for j, part in enumerate(lines[::-1]):
            c.text((x, y0 + 0.62 + 0.42 * j), part, size="footnotesize")
        for j, (name, model, view, scale) in enumerate(ends):
            y = 3.6 - 1.95 * j
            show(c, model, (*view, scale, (x, y)))
            c.label((x, y - 0.92), box_name(name), pos="center")
        if not ends:
            c.text((x, 3.6), "yes: D", size="footnotesize")
            c.text((x, 1.65), "no: C", size="footnotesize")
        if k in (3, 4, 5):
            for y in (3.6, 1.65):
                c.arrow((x + 0.72, y), (x + 1.12, y), color="muted", width=1.0)
