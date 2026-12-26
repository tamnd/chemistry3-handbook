"""O2, Chapter 14, fig:ser-three-stories. The four acts of a bean, a tablet and a mould, side by side."""

from _o2_14 import CENTRE, ENZYME, IN, OUT, dinner, floor, general, goes, mark, mould, move, page, panel, serine, tablet, words

from chb.figlib import FULL, figure

H = 3.55
R3 = 0.866
BENT = {2: (0, 0), 3: (-0.707, 0.707), 4: (1, 0), 7: (1.707, 0.707), 5: (1, -1), 6: (0, -1)}
HANGS = {6: (0, 0), 7: (-R3, -0.5), 2: (0, 1), 3: (R3, 1.5), 1: (-R3, 1.5), 5: (-2 * R3, 1), 4: (-2 * R3, 0), 8: (-2.35, -0.6)}       # an acyl group with its amine half


@figure("o2-14-same-two-moves-three-times", size=(FULL, H), aspect="auto", kind="story",
        alt="A table with three columns, a plate with beans, a tablet and a dish with a mould, and four rows, the four acts. In row 1, add, a serine attacks a teal carbon atom of a C=O in "
            "all columns, an amide, an ester and an amide in a ring of four. In row 2, leave, the acyl group hangs on the serine in all columns. Under the mould the amine half still hangs on the acyl group. In row 3 water comes in only in the first column. In row 4 the serine is free in the first "
            "column, and in the two others the acyl group still hangs on it.")
def stories(c):
    page(c, FULL, H)
    b, w, x0, h, top = 0.5, 4.02, 1.3, 1.78, 7.3
    cols = [x0 + k * w for k in range(3)]
    for x, things in zip(cols, (("a bean", dinner), ("a tablet", tablet), ("a mould", mould)), strict=True):
        name, draw = things
        draw(c, x + 1.1, 8.18, {"a bean": 0.95, "a tablet": 0.62, "a mould": 0.72}[name])
        words(c, x + 2.2, 8.15, name, pos="right")
    acts = (("A", ("an amide", "an ester", "a bent amide")), ("L", ("the amine leaves", "ring with OH leaves", "nobody leaves")), ("A", ("water comes in", "nobody comes", "nobody comes")),
            ("L", ("serine is free", "stays for days", "stays")))
    for r, (letter, says) in enumerate(acts):
        y0 = top - (r + 1) * h
        words(c, 0.12, y0 + 1.2, f"act {r + 1}", pos="right")
        for k, x in enumerate(cols):
            gone = r >= 2 and k > 0
            panel(c, x, y0 + 0.05, x + w - 0.08, y0 + h - 0.03, OUT if gone else "muted", 0.95 if gone else 0.985)
            floor(c, x + 0.1, x + (1.7 if r == 0 else 1.9), y0 + 0.36, 0.26, wave=0.03)
            if r == 0 or r == 3 and k == 0:
                serine(c, x + 0.62, y0 + 0.85, b)
            elif k == 2:                                        # the amine half stays on the acyl half
                _, at = general(c, "[CH3:7][O:6][C:2](=[O:3])[CH2:1][CH2:5][NH:4][CH3:8]", HANGS, x + 1.35, y0 + 0.83, names={7: "", 8: ""}, colours={4: OUT}, bond=b, anchor=6,
                                h={4: "left"})
                c.path([at(7), at(7) + (0, -0.55 * b)], color="ink", width=1.1)
                mark(c, at(2), CENTRE, k=0.6, r=0.19)
            else:
                _, at = serine(c, x + 0.85, y0 + 0.83, b, acyl="")
                mark(c, at(2), CENTRE, k=0.6, r=0.19)
            if r == 0:
                if k == 2:
                    _, at = general(c, "[C:2]1(=[O:3])[N:4]([CH3:7])[CH2:5][CH2:6]1", BENT, x + 2.15, y0 + 1.12, names={7: ""}, colours={4: OUT}, bond=b, anchor=2)
                else:
                    _, at = general(c, "[CH3:1][C:2](=[O:3])[CH3:4]", {1: (-R3, -0.5), 2: (0, 0), 3: (0, 1), 4: (R3, -0.5)}, x + 2.2, y0 + 1.02, names={1: "", 4: ("NHR", "OR")[k]},
                                    colours={4: OUT}, bond=b, anchor=2)
                mark(c, at(2), CENTRE, k=0.6, r=0.19)
                goes(c, (x + 1.12, y0 + 0.9), (x + 1.88, y0 + 1.03), IN, 1.1)
                words(c, x + w - 0.2, y0 + 0.35, says[k], pos="left")
            else:
                words(c, x + w - 0.2, y0 + 0.82, says[k], IN if says[k] == "water comes in" else OUT if gone or r == 1 else ENZYME, "left")
            if r == 2 and k == 0:
                words(c, x + 2.75, y0 + 1.45, "$\\mathrm{H_2O}$", IN)
                goes(c, (x + 2.4, y0 + 1.42), (x + 1.15, y0 + 1.34), IN, 1.1)
        move(c, letter, 0.45, y0 + 0.65, 0.21, light=r > 1)
