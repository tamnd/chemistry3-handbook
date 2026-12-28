"""Q2, Chapter 7, fig:cnf-equals. The nine choices of pentane in four groups. The carbon atoms are drawn with bonds of 1.53 angstroms and angles of 109.5 degrees."""
from _q2_07 import FIELD, FULL, GREY, HYBRID, chain, dashes, figure, flat, frame, molecule, page, words

LEFT = {"aa": (0, None), "a+": (1, 1), "+a": (2, 1), "a−": (1, 0), "−a": (2, 0), "++": (3, 1), "−−": (3, 0), "+−": (4, 1), "−+": (4, 0)}


@figure("q2-07-count-with-equals", size=(FULL, 3.0), aspect="auto", kind="drawing",
        alt="Four frames with chains of five carbon atoms. The first frame has one chain, a a, a flat zigzag. The second has four chains, a plus, plus a, a minus and minus a. An equals sign joins those that are the same chain read from the other end, and dashed lines join mirror images. The third frame has plus plus and its mirror image minus minus. The fourth has plus minus and minus plus with an equals sign.")
def equals(c):
    page(c, FULL, 3.0)
    x = (1.3, 4.0, 6.75, 9.45, 12.05)
    for (x0, x1), n, w in (((0.05, 2.5), 1, "stretched"), ((2.7, 8.05), 4, "one bend"), ((8.25, 10.65), 2, "a coil"), ((10.85, 13.35), 2, "a bump")):
        frame(c, x0, 0.75, x1, 6.55)
        words(c, (x0 + x1) / 2, 7.15, w)
        words(c, (x0 + x1) / 2, 0.3, f"{n} of 9", color=GREY)
    for name, (col, row) in LEFT.items():
        y = 3.75 if row is None else (5.0, 2.15)[1 - row]
        atoms = flat(chain(name), 1, 3, 2)
        molecule(c, atoms, (x[col], y), scale=0.42, turn=-18, tilt=12, size=0.85)
        words(c, x[col], y - 1.05, " ".join(name))
    words(c, 5.38, 5.0, "=", color=FIELD)
    words(c, 5.38, 2.15, "=", color=FIELD)
    for a in (1, 2, 3):
        dashes(c, (x[a], 3.72), (x[a], 3.1), color=HYBRID)
    c.segment((x[4] - 0.08, 3.68), (x[4] - 0.08, 3.18), color=FIELD, width=1.0)
    c.segment((x[4] + 0.08, 3.68), (x[4] + 0.08, 3.18), color=FIELD, width=1.0)
    words(c, 5.38, 3.4, "mirror", color=HYBRID)
