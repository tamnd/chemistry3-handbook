"""A2, Chapter 13, fig:wrg-aquatolide. The two structures of aquatolide with all atoms at the same places and the changed bonds in colour."""

from _a2_13 import A, B, FULL, GREY, STRUT, elements, figure, math, page, plate, tint, wire


@figure("a2-13-aquatolide-old-new", size=(FULL, 2.6), aspect="auto", kind="structure",
        alt="Two drawings with the same places for all atoms. The carbon atoms 2, 3, 9 and 10 stand at the corners of a square. "
            "Left, 1989: the bonds go around the square, and the bonds 2-10 and 3-9 are in colour. Right, 2012: the bonds in "
            "colour are the two diagonals 2-9 and 3-10. A ring of five with an oxygen atom lies above, a ring of seven on the "
            "right, and two carbon atoms make a bridge on the left.")
def aquatolide_old_new(c):
    page(c, FULL, 2.6)
    s = 1.0
    ring = [(2.446 + 1.383 * math.cos(math.radians(t)), -0.6 + 1.383 * math.sin(math.radians(t))) for t in (102.86, 51.43, 0, -51.43, -102.86)]
    at = {"2": (0, 0), "3": (1.2, 0), "9": (1.2, -1.2), "10": (0, -1.2), "1": (-1.2, 0), "11": (-1.2, -1.2), "13": (-2.2, -1.0), "14": (-1.45, -2.2),
          "12": (0.75, 1.15), "O": (-0.75, 1.15), "O1": (1.25, 2.05), "4": ring[0], "5": ring[1], "6": ring[2], "7": ring[3], "8": ring[4],
          "15": (ring[3][0] + 0.6, ring[3][1] - 0.85), "O2": (ring[4][0] - 0.25, ring[4][1] - 1.0)}
    both = [("2", "3"), ("9", "10"), ("1", "2"), ("1", "11"), ("10", "11"), ("11", "13"), ("11", "14"), ("3", "12"), ("12", "O"), ("O", "1"), ("12", "O1"),
            ("3", "4"), ("4", "5"), ("5", "6"), ("6", "7"), ("7", "8"), ("8", "9"), ("7", "15"), ("8", "O2")]
    for x, words, new, ink in ((2.4, "1989", [("2", "10"), ("3", "9")], B), (9.2, "2012", [("2", "9"), ("3", "10")], A)):
        here = {k: (x + s * p[0], 3.8 + s * p[1]) for k, p in at.items()}
        wire(c, here, both + new, double={("6", "7"), ("12", "O1"), ("8", "O2")}, strong=new, colour=ink)
        for k in ("O", "O1", "O2"):
            plate(c, here[k], STRUT + "O", colour=elements.word_colour("O"))
        for k in ("2", "3", "9", "10"):
            c.circle(here[k], 0.24, color=ink, width=1.0, fill=tint(ink, 0.8))
            c.text(here[k], k, size="footnotesize")
        c.text((x + 1.1, 0.35), STRUT + words, color=ink)
    c.segment((6.75, 0.4), (6.75, 6.2), color=GREY, width=0.6, dash="dotted")
