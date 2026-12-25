"""A3, Chapter 8, fig:ppr-lab-strip. A strip of the lab before and after the run."""

from _a3_08 import BROWN, FIRST, PENCIL, SECOND, measure, oval, page, strip, words

from chb.figlib import FULL, figure

H = 3.4


@figure("a3-08-lab-strip-with-marks", size=(FULL, H), kind="drawing",
        alt="Two strips, 2 cm wide and 10 cm long. The left one has the words salt 1 at its upper end, a pencil line 2 cm above its lower end, and a brown spot on "
            "it. The right one has a pencil mark for the front and two example spots, with arrows from the line to the middle of each and to the front.")
def two(c):
    page(c, FULL, H)
    k = 0.078
    for x, run in ((3.6, False), (9.6, True)):
        at = strip(c, x, 2.0, 20 * k * 1.35, k, low=-20, high=80, wet=62 if run else None, front=62 if run else None)
        words(c, x, at(74), "salt 1", PENCIL)
        if run:
            oval(c, x, at(26), 0.38, 0.27, FIRST, 0.25)
            oval(c, x, at(45), 0.4, 0.29, SECOND, 0.25, ring=True)
            for j, (mm, ink) in enumerate(((26, FIRST), (45, SECOND), (62, PENCIL))):
                u = x + 1.35 + 0.42 * j
                c.arrow((u, at(0)), (u, at(mm)), color=ink, width=1.2, both=True)
            words(c, x + 2.45, at(62), "front", PENCIL, "right")
            words(c, x + 1.25, at(0) - 0.35, "line", PENCIL, "right")
        else:
            oval(c, x, at(0), 0.11, 0.11, BROWN, 0.1)
            measure(c, x - 1.3, at(-20), at(0), "2 cm", side=-1)
            measure(c, x + 1.3, at(-20), at(80), "10 cm")
            c.arrow((x - 1.05, at(83)), (x + 1.05, at(83)), color="ink", width=1.0, both=True)
            words(c, x, at(83) + 0.33, "2 cm")
    words(c, 9.6, at(83) + 0.33, "an example, no result", "mutedtext")
