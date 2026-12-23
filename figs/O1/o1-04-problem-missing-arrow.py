"""O1, Chapter 4, fig:psh-missing-arrow. A problem: three steps, and each of them lacks one arrow."""

from _o1_04 import page, part, state, way, words

from chb.figlib import FULL, figure

H = 3.6


@figure("o1-04-problem-missing-arrow", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Three steps, each with its products. A: ammonia and chloromethane give methylammonium and chloride. "
            "B: ethene and an oxonium ion give the ion with CH3 and CH2 with a plus sign, and water. C: water and "
            "methanal with a proton at oxygen give an ion with an OH group and an OH2 group at one carbon atom. "
            "Each step has only one of its two arrows.")
def problem_missing_arrow(c):
    page(c, FULL, H)
    for t, name, keep, y in (("A", "ammonia-and-chloromethane", (1,), 7.72), ("B", "ethene-and-oxonium", (2,), 4.85),
                             ("C", "water-and-protonated-methanal", (1,), 1.6)):
        words(c, 0.4, y + 1.1, t, "accent")
        m = part(name, *keep)
        letters = "all" if t == "B" else (4, 5)
        state(c, m, 1, 0.9, y, bond=0.95, letters=letters)
        x = way(c, 6.1, y)
        state(c, m, 2, x + 0.55, y, bond=0.95, letters=letters)
    for y in (3.25, 6.55):
        c.segment((0.2, y), (13.2, y), color="light", width=0.8)
