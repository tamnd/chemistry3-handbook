"""F7, Chapter 2, fig:knd-path. The six questions as a path, with one molecule at each end."""

from _f7 import page
from _f7_02 import Z, allene, ask, cell, ethane, lying, only_centre, read

from chb.figlib import FULL, figure


@figure("f7-02-one-question-at-a-time", size=(FULL, 3.6), kind="drawing",
        alt="A path of six questions. 1, a line? Yes leads to carbon dioxide and hydrogen cyanide. 2, a cube? Yes leads to methane and sulfur hexafluoride. 3, which main axis? No axis leads to methanol, to a chain with a centre and to a molecule with nothing. 4, axes across? No leads to the left, with the letter C, yes to the right, with the letter D. On both sides follow 5, a mirror across, and 6, a mirror along, with one molecule at each end.")
def path(c):
    page(c, FULL, 3.6)
    left = 0.25
    # questions 1 to 3: the ends stand at the right
    ends = [("yes", [("Doh", read("carbon-dioxide"), (14, 10), 0.42), ("Cov", read("hydrogen-cyanide"), (14, 10), 0.42)]),
            ("yes", [("Td", read("methane"), (24, 18), 0.5), ("Oh", read("sulfur-hexafluoride"), (24, 18), 0.34)]),
            ("no axis", [("Cs", read("methanol"), (60, 12), 0.46), ("Ci", only_centre(), (30, 12), 0.33), ("C1", read("bromochlorofluoromethane"), (30, 12), 0.4)])]
    for k, (words, (answer, molecules)) in enumerate(zip(("A line?", "A cube?", "Which main axis?", "Axes across?"), [*ends, ("", [])], strict=True)):
        y = 8.6 - 1.42 * k
        ask(c, (left, y), k + 1, words)
        if k < 3:
            c.arrow((left + 1.8, y - 0.38), (left + 1.8, y - 1.02), color="ink", width=1.1)
            c.text((left + 1.95, y - 0.68), ("no", "no", "order n")[k], pos="right", gap=0, size="footnotesize")
            c.arrow((left + 3.4, y), (left + 4.6, y), color="muted", width=1.1)
            c.text((left + 3.98, y + 0.22), answer, size="footnotesize")
        for j, (name, model, way, scale) in enumerate(molecules):
            cell(c, (left + 5.65 + 2.5 * j, y), name, model, way, scale, beside=1.25 if k == 0 else 1.1)
    # question 4 parts the path
    y4 = 8.6 - 4.26
    c.arrow((left + 1.8, y4 - 0.38), (left + 1.8, y4 - 0.85), color="ink", width=1.1)
    c.text((left + 1.95, y4 - 0.6), "no: letter C", pos="right", gap=0, size="footnotesize")
    c.path([(left + 3.4, y4), (left + 8.4, y4), (left + 8.4, y4 - 0.85)], width=1.1, arrow="->")
    c.text((left + 8.2, y4 + 0.22), "yes: letter D", pos="left", gap=0, size="footnotesize")
    sides = [(left, [("C2h", read("e-1-2-dichloroethene", Z), (0, 60), 0.36), ("C3v", read("ammonia"), (90, 18), 0.6), ("C2", read("hydrogen-peroxide"), (20, 14), 0.55)]),
             (left + 6.6, [("D3h", read("boron-trifluoride"), (20, 25), 0.46), ("D2d", lying(allene()), (24, 24), 0.33), ("D3", lying(ethane(25)), (24, 14), 0.44)])]
    for x, three in sides:
        for k, (words, (name, model, way, scale)) in enumerate(zip(("A mirror across?", "A mirror along?", None), three, strict=True)):
            y = y4 - 1.23 - 1.25 * k
            if words:
                ask(c, (x, y), 5 + k, words)
                c.arrow((x + 1.8, y - 0.38), (x + 1.8, y - 0.85), width=1.1)
                c.text((x + 1.95, y - 0.61), "no", pos="right", gap=0, size="footnotesize")
                c.arrow((x + 3.4, y), (x + 4.15, y), color="muted", width=1.1)
                c.text((x + 3.75, y + 0.22), "yes", size="footnotesize")
            else:
                c.text((x + 1.8, y), "only the turns", size="footnotesize")
                c.arrow((x + 3.4, y), (x + 4.15, y), color="muted", width=1.1)
            cell(c, (x + 5.05, y), name, model, way, scale)
