"""A1, Chapter 2, fig:sep-four-doors. Water, acid, fire or oxidising acid, and a melt as four doors, with what each opens and what it costs."""

from _a1_02 import ANALYTE, STRUT, TITRANT, W, go, lines, page, tint

from chb.figlib import FULL, figure

H = 2.75
DOORS = (("water", ("table salt,", "sugar"), "#DCEBFA", 0.25), ("acid", ("chalk, rust,", "most metals"), "#FBE7C6", 0.55),
         ("fire or", ("food, leaves,", "all that lived"), "#F6C7A0", 0.9), ("melt", ("sand, glass,", "rocks"), "#E98B6D", 1.25))


@figure("a1-02-four-doors", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Four doors side by side, each heavier and hotter in colour than the one before. Water opens table salt and sugar. Acid opens chalk, rust and most metals. Fire or an "
            "oxidising acid opens food, leaves, all that lived. A melt opens sand, glass and rocks. Below, a wedge grows from left to right: what may be lost or brought in.")
def doors(c):
    page(c, FULL, H)
    s = W / 4
    for i, (name, what, colour, _) in enumerate(DOORS):
        x = i * s + 0.45
        c.polygon([(x, 2.5), (x + 2.45, 2.5), (x + 2.45, 5.6), (x, 5.6)], fill="#F8FAFC", color="#4B5563", width=1.0 + 0.6 * i)
        c.polygon([(x + 0.25, 2.5), (x + 2.2, 2.5), (x + 2.2, 5.35), (x + 0.25, 5.35)], fill=colour, color="#4B5563", width=0.9 + 0.3 * i)
        c.circle((x + 1.98, 3.75), 0.09, n=20, fill="#4B5563", color=None)
        lines(c, x + 1.2, 4.55, ("\\textbf{fire or}", "\\textbf{oxidising}", "\\textbf{acid}") if name == "fire or" else (f"\\textbf{{{name}}}",))
        lines(c, x + 1.22, 1.85, what)
    c.polygon([(0.45, 0.75), (13.0, 0.75), (13.0, 1.2)], fill=tint(TITRANT, 0.45), color=TITRANT, width=0.9)
    c.text((0.45, 0.32), STRUT + "the price: what may leave, and what may come in", pos="right", color=TITRANT)
    go(c, (9.4, 0.32), (12.9, 0.32), color=TITRANT, width=1.1)
    assert ANALYTE
