"""F3, Chapter 11, fig:man-reference-material. A bottle with the paper that belongs to it."""

from _f3_11 import KNOWN, bottle, tint

from chb.figlib import FULL, figure

LINES = (("What is in it?", "iodine, 130.9 mg in 1 kg"), ("How sure is it?", "± 6.5 mg/kg, in 95 of 100 cases"), ("How was it measured?", "with two different methods"),
         ("How much must I take?", "at least the printed number of grams"), ("How do I keep it?", "closed and dry, until its last date"))


@figure("f3-11-reference-material", size=(FULL, 2.2), kind="drawing",
        alt="On the left a bottle with powder. On the right a sheet of paper with five questions and answers: what is in it, how sure is it, how "
            "was it measured, how much must I take, and how do I keep it.")
def reference_material(c):
    bottle(c, 0.6, 0.15, 1.05, 1.75, tint("ink", 0.72))
    c.polygon([(0.13, 0.55), (1.07, 0.55), (1.07, 1.05), (0.13, 1.05)], fill="white", color=KNOWN, width=0.9)
    c.text((0.6, 0.9), "tablets,", pos="center", size="footnotesize")
    c.text((0.6, 0.7), "ground", pos="center", size="footnotesize")
    c.polygon([(1.7, 0), (6.9, 0), (6.9, 2.1), (1.7, 2.1)], fill="white", color="ink", width=0.8)
    c.text((1.85, 1.9), "Certificate", pos="right", gap=0, color=KNOWN)
    for k, (ask, say) in enumerate(LINES):
        y = 1.58 - 0.34 * k
        c.text((1.85, y), ask, pos="right", gap=0, size="footnotesize")
        c.text((3.8, y), say, pos="right", gap=0, size="footnotesize", color=KNOWN if k < 2 else "ink")
        c.segment((1.85, y - 0.16), (6.75, y - 0.16), color=tint("ink", 0.8), width=0.4)
