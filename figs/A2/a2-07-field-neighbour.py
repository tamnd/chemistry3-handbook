"""A2, Chapter 7, fig:shi-field. The strip with the seventh question, and one proton asked in three molecules."""

from _a2_07 import FULL, PROTON, STRUT, WIDE, Sheet, draw, figure, nucleus, page, strip

THREE = (("butane", "0.9", 0.88, "CH$_{3}$ on a chain"), ("toluene", "2.4", 2.36, "CH$_{3}$ on a ring"), ("chloromethane", "3.0", 3.05, "CH$_{3}$ on chlorine"))


@figure("a2-07-field-neighbour", size=(FULL, 3.6), aspect="auto", kind="story",
        alt="On top the strip of the fourteen questions, with what is around it in colour. Below stand butane, toluene and chloromethane, "
            "each with one coloured CH3 group. Lines lead from them down to an axis of shifts from 4 to 0 ppm, to 0.9, 2.4 and 3.0.")
def field(c):
    page(c, FULL, 3.6)
    strip(c, 0, WIDE, 9.02, 7)
    s = Sheet(c, (0.6, WIDE - 0.6, 1.15, 2.45), 4, 0, "proton", range(5), "shift of the CH$_{3}$ in ppm", mark=False)
    for k, (name, word, v, about) in enumerate(reversed(THREE)):
        x = 2.4 + 4.35 * k
        draw(c, name, x, 5.0, 0.72, letters=(1,), highlight=(1,))
        c.text((x, 6.28), STRUT + about)
        s.bar(v, 0.95, colour=PROTON, width=2.2)
        c.arrow((x, 4.0), (s.x(v), 2.95), color=PROTON, width=1.0, dash="dashed")
        c.text((s.x(v) + 0.45, 2.05), STRUT + word, color=PROTON)
    nucleus(c, 0.35, 6.28)
