"""I3, Chapter 8, the opening, Section 1 and the start of Section 2: one arrow and three stories. fig:mig-opening, fig:mig-methyl-manganese,
fig:mig-three-stories, fig:mig-count, fig:mig-check-empty, fig:mig-heavy-carbon, fig:mig-one-falls."""

from _i3 import EMPTY, HYDROGEN, METAL, OXYGEN, SOFT, bold, cross, hook, page, panel, say
from _i3_01 import table
from _i3_08 import MARK, chip, go, octa
from _i3_complex import SIX, Mol, draw

from chb.figlib import FULL, figure, tint

FIVE_CO = dict.fromkeys(("bl", "br", "fl", "fr", "down"), "CO")
FOUR_CO = dict.fromkeys(("fl", "br", "fr", "down"), "CO")


@figure("i3-08-opening-one-arrow-three-stories", size=(FULL, 2.45), aspect="auto", kind="mechanism",
        alt="Left a manganese atom with a methyl group and five carbon monoxide, and one more carbon monoxide beside it. An arrow with a question mark leads to a "
            "manganese atom with an acetyl group and five carbon monoxide.")
def opening(c):
    page(c, FULL, 2.45)
    octa(c, (2.35, 4.1), up="CH3", **FIVE_CO)
    say(c, 4.35, 4.1, "+", size="large")
    chip(c, (4.95, 4.1), "CO")
    c.arrow((5.65, 4.1), (8.35, 4.1), width=1.8)
    say(c, 7.0, 4.5, bold("who moved?"))
    octa(c, (10.9, 4.1), up="acetyl", **FIVE_CO)
    say(c, 2.35, 2.35, "a methyl group", color="mutedtext")
    say(c, 10.9, 2.35, "an acetyl group", color="mutedtext")
    for k, words in enumerate(("the methyl group", "a neighbour", "the one from outside")):
        x = 0.25 + 4.45 * k
        panel(c, x, 0.3, x + 4.15, 1.6, fill=SOFT)
        say(c, x + 2.07, 1.25, bold(f"story {k + 1}"))
        say(c, x + 2.07, 0.7, words)


def methyl():
    """CH3Mn(CO)5 with typical lengths: 185 pm to carbon monoxide and 218 pm to the methyl group."""
    m = Mol().atom("Mn", (0, 0, 0))
    for way in SIX:
        if way == (0, 0, 1):
            continue
        m.carbonyl(0, way, 1.85)
    m.atom("C", (0, 0, 2.18), 0)
    k = len(m.atoms) - 1
    for x, y in ((1.03, 0), (-0.515, 0.892), (-0.515, -0.892)):
        m.atom("H", (x, y, 2.55), k)
    return m


@figure("i3-08-methyl-manganese", size=(FULL, 2.2), aspect="auto", kind="molecule-3d",
        alt="A manganese atom in the middle with a methyl group above it and five carbon monoxide, four round it and one below. Words name the four neighbours at the "
            "side as cis and the one below as trans.")
def molecule(c):
    page(c, FULL, 2.2)
    draw(c, (4.6, 2.65), methyl(), 24, 16, 0.66)
    x = 8.1
    for y, head, words, hue in ((4.75, "the methyl group", r"$\mathrm{CH_3}$, one electron for the count", HYDROGEN),
                                (2.95, "four at the side", r"\emph{cis} to the methyl group", OXYGEN),
                                (1.15, "one opposite", r"\emph{trans} to the methyl group", METAL)):
        c.rounded_rect(x, y - 0.42, x + 0.12, y + 0.42, 0.03, color=None, fill=hue)
        say(c, x + 0.3, y + 0.22, bold(head), pos="right")
        say(c, x + 0.3, y - 0.24, words, pos="right", color="mutedtext")


@figure("i3-08-three-stories-in-boxes", size=(FULL, 3.6), aspect="auto", kind="drawing",
        alt="Three columns. In the first an arrow goes from the methyl group to a neighbour, and the upper place is empty. In the second an arrow goes from a "
            "neighbour to the bond of the methyl group, and the side place is empty. In the third the arrow comes from outside, and no place is empty.")
def stories(c):
    page(c, FULL, 3.6)
    s, top, low = 0.95, 6.35, 2.35
    for k, name in enumerate(("1  the methyl group walks", "2  a neighbour pushes", "3  the one from outside")):
        x = 2.27 + 4.45 * k
        panel(c, x - 2.12, 0.15, x + 2.12, 8.95, name)
        c.arrow((x, 4.72), (x, 4.0), width=1.5)
        at = octa(c, (x, top), s, up="CH3", **FIVE_CO)
        if k == 0:
            go(c, (at["up"][0] - 0.44, at["up"][1] + 0.02), (at["bl"][0] - 0.12, at["bl"][1] + 0.29), -0.2, HYDROGEN)
            after = {"bl": "acetyl", "up": "empty"} | FOUR_CO
        elif k == 1:
            go(c, (at["bl"][0] + 0.05, at["bl"][1] + 0.29), (x - 0.06, top + 0.6), -0.16, OXYGEN)
            after = {"up": "acetyl", "bl": "empty"} | FOUR_CO
        else:
            chip(c, (x + 1.55, top + 1.62), "CO")
            go(c, (x + 1.5, top + 1.34), (x + 0.1, top + 0.62), 0.28, EMPTY)
            after = {"up": "acetyl"} | FIVE_CO
        octa(c, (x, low), s, **after)
        say(c, x, 0.5, ("empty place above", "empty place at the side", "no empty place")[k], color="mutedtext", size="footnotesize")


@figure("i3-08-count-through-the-step", size=(FULL, 2.75), aspect="auto", kind="drawing",
        alt="Three complexes in a row with their sums. With the methyl group seven plus one plus ten is eighteen. With the acetyl group and an empty place seven plus "
            "one plus eight is sixteen. With a new carbon monoxide it is eighteen again.")
def count(c):
    page(c, FULL, 2.75)
    w = [3.1, 3.45, 3.45, 3.3]
    for k, held in enumerate(({"up": "CH3"} | FIVE_CO, {"bl": "acetyl", "up": "empty"} | FOUR_CO, {"bl": "acetyl", "up": "CO"} | FOUR_CO)):
        x = 4.93 + 3.42 * k
        octa(c, (x, 5.25), 0.9, **held)
        if k < 2:
            c.arrow((x + 1.52, 6.4), (x + 1.98, 6.4), width=1.5)
    table(c, 0.1, 3.6, w, [("", "before", "between", "after"), ("manganese", "7", "7", "7"), ("group with carbon", "1", "1", "1"),
                           ("carbon monoxide", r"$5\times2$", r"$4\times2$", r"$5\times2$"),
                           (bold("total"), bold("18"), bold("16"), bold("18")), ("oxidation number", "1", "1", "1")], 0.56)


@figure("i3-08-check-what-is-empty", size=(FULL, 1.4), aspect="auto", kind="mechanism",
        alt="Three complexes A, B and C. A has a methyl group, four carbon monoxide and a free corner. B has an acetyl group and five carbon monoxide. C has an acetyl "
            "group, four carbon monoxide and a free corner.")
def check_empty(c):
    page(c, FULL, 1.4)
    for k, held in enumerate(({"up": "CH3"} | FOUR_CO, {"up": "acetyl"} | FIVE_CO, {"bl": "acetyl"} | FOUR_CO)):
        x = 2.4 + 4.45 * k
        say(c, x - 1.75, 3.1, bold("ABC"[k]), size="large")
        octa(c, (x, 1.75), **held)


@figure("i3-08-heavy-carbon-from-outside", size=(FULL, 2.0), aspect="auto", kind="mechanism",
        alt="The methyl complex and a carbon monoxide with heavy carbon. Two products are drawn. The one with the heavy carbon beside the acetyl group is found, the one "
            "with the heavy carbon in the acetyl group is not.")
def heavy(c):
    page(c, FULL, 2.0)
    octa(c, (1.75, 2.35), 0.95, up="CH3", **FIVE_CO)
    say(c, 3.45, 2.35, "+", size="large")
    chip(c, (4.15, 2.35), "mark")
    c.arrow((4.85, 2.35), (6.15, 2.35), width=1.8)
    for x, y, held, words, good in ((8.05, 2.35, {"bl": "acetyl", "up": "mark"} | FOUR_CO, "found", True),
                                    (11.75, 2.35, {"up": "heavy"} | FIVE_CO, "not found", False)):
        octa(c, (x, y), 0.95, **held)
        (hook if good else cross)(c, x - 0.95, 0.42)
        say(c, x - 0.6, 0.42, bold(words), pos="right")
    say(c, 8.05, 4.6, "the mark stands beside", color="mutedtext")
    say(c, 11.75, 4.6, "the mark stands inside", color="mutedtext")


@figure("i3-08-one-story-falls", size=(FULL, 1.65), aspect="auto", kind="drawing",
        alt="A table with three stories. The first and the second foretell the heavy carbon beside the acetyl group, and that was found. The third foretells it in the "
            "acetyl group, and that was not found.")
def falls(c):
    page(c, FULL, 1.65)
    rows = [("the story", "marks in the acetyl group", "found: none of 1"), ("1  the methyl group walks", "0 of 1", ""), ("2  a neighbour pushes", "0 of 1", ""),
            ("3  the one from outside does it", "1 of 1", "")]
    table(c, 0.1, 3.95, [5.2, 4.6, 3.5], rows, 0.82, tone={3: tint(MARK, 0.88)})
    for k in range(3):
        y = 3.95 - (k + 1.5) * 0.82
        (hook if k < 2 else cross)(c, 10.75, y)
        say(c, 11.15, y, "fits" if k < 2 else "falls", pos="right")
