"""O2, Chapter 13, fig:sug-opening. A jar of honey that has gone white and hard, and a bottle of clear syrup."""

from _o2_13 import GREY, HONEY, SYRUP, jar, oval, page, say, tint

from chb.figlib import FULL, figure

H = 2.6


@figure("o2-13-opening-two-jars", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Left, a jar full of pale, grainy honey in which a spoon stands upright by itself. Right, a jar with a clear yellow syrup, and a spoon that leans on the rim, with a thread of syrup.")
def jars(c):
    page(c, FULL, H)
    c.segment((0.6, 1.0), (12.86, 1.0), color=GREY, width=1.6)
    jar(c, 3.6, 1.0, 3.1, 3.5, 0.78, tint(HONEY, 0.6), grains=150)
    c.segment((3.9, 3.3), (3.9, 5.6), color=GREY, width=3.6)
    oval(c, (3.9, 5.75), 0.2, 0.42, fill=tint(GREY, 0.7))
    jar(c, 9.8, 1.0, 3.1, 3.5, 0.78, SYRUP)
    for dx, y, r in ((-0.9, 2.6, 0.06), (0.4, 3.1, 0.05), (0.9, 2.0, 0.05)):
        c.circle((9.8 + dx, y), r, color="white", width=0.8)
    c.segment((9.0, 1.35), (11.35, 5.35), color=GREY, width=3.0)
    oval(c, (8.9, 1.32), 0.36, 0.17, fill=tint(GREY, 0.7))
    say(c, 3.6, 0.45, "honey, white and hard")
    say(c, 9.8, 0.45, "syrup of cut table sugar, clear")
