"""O1, Chapter 12, fig:rad-bromine-first. A bromine atom at the two ends of the double bond of propene, and the second step."""

from _o1_12 import BR, KJ, RIGHT, WRONG, page, state, step, way, words

from chb.figlib import FULL, figure

H = 3.35


@figure("o1-12-first-comes-bromine", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Three rows with hooks. First row: a bromine atom joins the end carbon of propene, and the single electron is on the middle carbon, a "
            "secondary radical, C-H bond 413. Second row: it joins the middle carbon, and the single electron is on the end carbon, a primary "
            "radical, C-H bond 423. Third row: the secondary radical takes the hydrogen of hydrogen bromide, which gives 1-bromopropane and a "
            "bromine atom.")
def first_comes_bromine(c):
    page(c, FULL, H)
    rows = [("bromine-atom-and-propene-end", 7.0, "to the end", "secondary", KJ["secondary-H"], RIGHT),
            ("bromine-atom-and-propene-middle", 5.0, "to the middle", "primary", KJ["primary-H"], WRONG)]
    for name, y, t, rank, kj, colour in rows:
        m = step(name)
        state(c, m, 1, 0.5, y, bond=1.05, letters="all")
        x = way(c, 5.2, y, 0.7)
        state(c, m, 2, x + 0.4, y, bond=1.05, letters="all")
        words(c, 0.3, y + 0.85, t, "mutedtext", pos="right")
        words(c, 10.65, y + 0.22, rank, colour, pos="right")
        words(c, 10.65, y - 0.24, f"C-H costs {kj}", "mutedtext", pos="right")
    c.segment((0.2, 3.25), (13.2, 3.25), color="light", width=0.8)
    m = step("bromopropyl-radical-and-hydrogen-bromide")
    words(c, 0.3, 2.75, "then hydrogen bromide", "mutedtext", pos="right")
    state(c, m, 1, 0.5, 1.75, bond=1.05, letters="all")
    x = way(c, 5.2, 1.75, 0.7)
    state(c, m, 2, x + 0.4, 1.75, bond=1.05, letters="all")
    words(c, 10.65, 1.97, "and the next", BR, pos="right")
    words(c, 10.65, 1.51, "bromine atom", BR, pos="right")
