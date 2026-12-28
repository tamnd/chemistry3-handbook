"""I3, Chapter 8, Section 2: what the marked carbon says. fig:mig-way-back, fig:mig-one-two-one, fig:mig-film, fig:mig-bands,
fig:mig-shown, fig:mig-check-label."""

from _i3 import EMPTY, HYDROGEN, SHORE, SOFT, bold, cross, page, panel, say
from _i3_01 import table
from _i3_08 import AXIAL, MARK, chip, go, look, octa, shares

from chb.figlib import FULL, figure, tint

MARKED = ("mark", "CO", "CO", "CO")


def put(four, k, what):
    out = list(four)
    out[k] = what
    return out


@figure("i3-08-way-back-four-places", size=(FULL, 3.0), aspect="auto", kind="mechanism",
        alt="Four pairs of drawings seen from above. In each pair another of the four side places loses its carbon monoxide, and the methyl group goes there. "
            "Once the mark is lost, twice it ends beside the methyl group, once opposite.")
def back(c):
    page(c, FULL, 3.0)
    for k in range(4):
        x = 1.72 + 3.34 * k
        panel(c, x - 1.6, 0.12, x + 1.6, 7.5, fill="white")
        at = look(c, (x, 5.85), "acetyl", MARKED, 0.95)
        cross(c, *at[k], r=0.24, width=2.2)
        c.arrow((x, 4.42), (x, 3.92), width=1.5)
        look(c, (x, 2.5), "CO", put(MARKED, k, "CH3"), 0.95)
        say(c, x, 0.5, bold(("mark lost", "cis", "trans", "cis")[k]))


@figure("i3-08-one-two-one", size=(FULL, 2.2), aspect="auto", kind="graph",
        alt="Two groups of bars. If the methyl group walks, 25 percent have no mark, 50 percent have it cis and 25 percent trans. If carbon monoxide moves, it is 25, 75 "
            "and 0 percent.")
def bars(c):
    page(c, FULL, 2.2)
    low, k = 0.95, 3.6
    for g, (story, words) in enumerate((("walk", "the methyl group walks"), ("push", "the carbon monoxide moves"))):
        x = 1.0 + 6.5 * g
        c.segment((x, low), (x + 5.5, low), color="ink", width=1.0)
        for y in (0.25, 0.5, 0.75):
            c.segment((x, low + k * y), (x + 5.5, low + k * y), color="light", width=0.6)
            if g == 0:
                say(c, x - 0.12, low + k * y, rf"{round(100 * y)}\,\%", pos="left", size="footnotesize")
        got = shares((0,), story)
        for i, (key, name) in enumerate((((), "no mark"), (("cis",), "cis"), (("trans",), "trans"))):
            v, m = float(got.get(key, 0)), x + 0.95 + 1.8 * i
            hue = SHORE if i == 0 else MARK
            if v:
                c.rounded_rect(m - 0.55, low, m + 0.55, low + k * v, 0.02, color=hue, width=1.0, fill=tint(hue, (0.6, 0.78, 0.45)[i]))
            say(c, m, low + k * v + 0.25, bold(rf"{round(100 * v)}\,\%"))
            say(c, m, low - 0.3, name)
        say(c, x + 2.75, 5.0, bold(words))


@figure("i3-08-film-of-the-methyl-group", size=(FULL, 1.85), aspect="auto", kind="mechanism",
        alt="Four frames seen from above. The acetyl group in the middle with one marked neighbour, then a side place is empty, then the methyl group goes there, "
            "then it stands opposite the mark.")
def film(c):
    page(c, FULL, 1.85)
    frames = (("acetyl", MARKED, "one place is marked"), ("acetyl", put(MARKED, 2, "empty"), "one CO has left"),
              ("acetyl", put(MARKED, 2, "empty"), "the methyl group walks"), ("CO", put(MARKED, 2, "CH3"), "trans to the mark"))
    for k, (middle, four, words) in enumerate(frames):
        x = 1.68 + 3.37 * k
        look(c, (x, 2.65), middle, four, 1.0)
        if k == 2:
            go(c, (x + 0.35, 2.36), (x + 0.42, 1.9), 0.22, HYDROGEN)
        say(c, x, 0.7, bold(str(k + 1)))
        say(c, x, 0.27, words, size="footnotesize", color="mutedtext")
        if k < 3:
            c.arrow((x + 1.6, 4.35), (x + 1.95, 4.35), width=1.3)


@figure("i3-08-cis-and-trans-bands", size=(FULL, 2.5), aspect="auto", kind="spectrum",
        alt="Four rows with lines at wavenumbers. The carbonyl of the acetyl group lies at 1664 and with heavy carbon at 1625. The carbon monoxide opposite the acetyl "
            "group lies at 2003 and with heavy carbon at 1963. Opposite a methyl group it is 1991 and 1949.")
def bands(c):
    page(c, FULL, 2.5)
    x = lambda v: 4.6 + (2050 - v) / 460 * 8.4
    low = 0.95
    c.arrow((x(2050), low), (x(1585), low), width=1.0)
    for v in range(1600, 2050, 100):
        c.segment((x(v), low), (x(v), low - 0.1), width=0.9)
        say(c, x(v), low - 0.33, f"{v:,}".replace(",", "{,}") if v > 9999 else str(v), size="footnotesize")
    say(c, 8.9, 0.17, r"wavenumber in $\mathrm{cm^{-1}}$", size="footnotesize")
    for k, (words, light, heavy, tone) in enumerate((("in the acetyl group", *AXIAL["acyl"], MARK), ("opposite the acetyl group", *AXIAL["trans acetyl"], MARK),
                                                     ("opposite the methyl group", *AXIAL["trans methyl"], MARK))):
        y = 4.75 - 1.45 * k
        c.segment((x(2050), y), (x(1590), y), color="light", width=0.8)
        say(c, 0.15, y + 0.35, bold(words), pos="right", size="footnotesize")
        c.segment((x(light), y), (x(light), y + 0.85), color="ink", width=2.6)
        c.segment((x(heavy), y), (x(heavy), y + 0.85), color=tone, width=2.6, dash="dashed")
        say(c, x(light) - 0.12, y + 0.6, rf"$\mathrm{{^{{12}}C}}$ {light}", pos="left", size="footnotesize") if k == 0 else say(
            c, x(light) + 0.0, y + 1.06, str(light), size="footnotesize")
        say(c, x(heavy) + 0.12, y + 0.6, rf"$\mathrm{{^{{13}}C}}$ {heavy}", pos="right", size="footnotesize", color=MARK)


@figure("i3-08-what-was-shown-in-1957-to-1967", size=(FULL, 2.05), aspect="auto", kind="drawing",
        alt="A table with four questions, the test for each and what was found, from 1957 to 1967.")
def shown(c):
    page(c, FULL, 2.05)
    rows = [("the question", "the test", "what was found"),
            ("does it go at all?", "add carbon monoxide", "an acetyl group"),
            ("is a bond broken first?", "speed at some temperatures", r"62 kJ/mol, the bond has 184"),
            ("is the new one inside?", r"$\mathrm{^{13}CO}$ from outside", "no, it stands beside"),
            ("who moves?", r"the way back with one $\mathrm{^{13}CO}$", "none : cis : trans = 1 : 2 : 1")]
    low = table(c, 1.35, 5.0, [3.95, 4.05, 4.1], rows, 0.95, size="footnotesize")
    for k, year in enumerate(("1957", "1962", "1967", "1967")):
        say(c, 0.65, 5.0 - (k + 1.5) * 0.95, bold(year))
    c.segment((1.2, low), (1.2, 4.05), color=EMPTY, width=1.6)


@figure("i3-08-check-another-label", size=(FULL, 1.75), aspect="auto", kind="mechanism",
        alt="Left the methyl complex seen from the side, with one marked neighbour beside the methyl group, and carbon monoxide without a mark. Right the same complex "
            "seen from above, with four arrows from the methyl group to its four neighbours.")
def check_label(c):
    page(c, FULL, 1.75)
    octa(c, (2.3, 2.2), up="CH3", bl="CO", br="mark", fl="CO", fr="CO", down="CO")
    say(c, 4.35, 2.2, "+", size="large")
    chip(c, (5.0, 2.2), "CO")
    c.arrow((5.7, 2.2), (7.3, 2.2), width=1.7)
    say(c, 6.5, 2.6, "where?")
    o = (10.2, 2.2)
    c.rounded_rect(o[0] - 2.5, 0.1, o[0] + 2.5, 4.3, 0.12, color=SHORE, width=0.8, fill=SOFT)
    look(c, o, "CH3", MARKED, 1.45, "white")
    for p, q in (((0, 0.32), (0, 1.1)), ((0.48, 0), (1.2, 0)), ((0, -0.32), (0, -1.1)), ((-0.48, 0), (-1.2, 0))):
        c.arrow((o[0] + p[0], o[1] + p[1]), (o[0] + q[0], o[1] + q[1]), color=HYDROGEN, width=1.8)
