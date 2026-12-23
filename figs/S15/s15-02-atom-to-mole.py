"""S15, Chapter 2, fig:doz-atom-to-mole. Gold from one atom to one mole. The still picture of interactive/atom-to-mole."""

from _s15 import MARK, page
from _s15_02 import GOLD, N_A, cube, sci, words

from chb.figlib import FULL, figure

M, DENSITY = 196.97, 19.3                          # g/mol, g/cm3 (pubchem2026)
STEPS = (0, 3, 6, 9, 12, 15, 18, 21)


def edge(n):
    """The edge in metres of a cube with n atoms of gold."""
    return (n * M / N_A / DENSITY) ** (1 / 3) / 100


def named(m):
    for unit, f in (("cm", 1e2), ("mm", 1e3), ("µm", 1e6), ("nm", 1e9)):
        if m * f >= (1 if unit != "mm" else 0.2):
            return f"{m * f:.2g} {unit}"


assert [named(edge(10 ** n)) for n in STEPS[1:]] == ["2.6 nm", "26 nm", "2.6e+02 nm", "2.6 µm", "26 µm", "0.26 mm", "2.6 mm"]
assert named(edge(N_A)) == "2.2 cm"
SEEN = (["one", "atom"], ["no eye", "sees it"], ["no eye", "sees it"], ["no eye", "sees it"], None, None, ["a grain", "of sand"],
        ["a crumb"], ["as wide as", "a finger"])


@figure("s15-02-atom-to-mole", size=(FULL, 2.2), kind="drawing",
        alt="Nine steps from left to right. One atom of gold, then cubes with a thousand, a million and so on, up to ten to the 21 atoms, and at last one mole. The cubes are drawn at one size. "
            "Their edges are 2.6 nm, 26 nm, 260 nm, 2.6 µm, 26 µm, 0.26 mm, 2.6 mm and 2.2 cm. Under them stands what you can see: nothing up to ten to the 15 atoms without a microscope, then a grain of sand, a crumb, a finger's width.")
def ladder(c):
    page(c, FULL, 2.2)
    w = 2.54 * FULL / 9
    c.path([(0.2, 3.0), (13.3, 3.0)], width=1.0, arrow="->")
    for k in range(9):
        x = (k + 0.5) * w
        last = k == 8
        if k:
            cube(c, x - 0.42, 3.45, 0.66, GOLD)
        else:
            c.circle((x, 3.8), 0.3, width=0.8, fill="#E3C170")
        c.circle((x, 3.0), 0.07, color=MARK, fill=MARK, width=0.4)
        c.label((x, 4.95), "1" if k == 0 else (sci(N_A) if last else rf"10^{{{STEPS[k]}}}"), pos="center", size="small" if last else "", color=MARK if last else "ink")
        c.text((x, 2.4), "" if k == 0 else named(edge(N_A if last else 10 ** STEPS[k])).replace("2.6e+02", "260"), pos="center", size="small")
        if SEEN[k]:
            words(c, x, 1.5, SEEN[k], pos="center", size="small")
    c.segment((4.1 * w, 1.85), (5.9 * w, 1.85), color=MARK, width=0.8)          # one text for two steps
    words(c, 5 * w, 1.5, ["only a good", "microscope"], pos="center", size="small")
