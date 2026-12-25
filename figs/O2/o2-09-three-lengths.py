"""O2, Chapter 9, fig:bnz-lengths. Three carbon-carbon bonds that start at one line, on a ruler in picometres."""

from _o2_09 import BRICK, OUT, page, words

from chb.figlib import FULL, figure, tint

H = 2.6
X0, UNIT = 2.7, 9.0 / 160


@figure("o2-09-three-lengths", size=(FULL, H), aspect="auto", kind="graph",
        alt="Three bonds from one start line, on a ruler from 0 to 160 pm. The single bond of ethane ends at 154, the bond of benzene at 139.7 and the double bond of ethene at 134 pm.")
def lengths(c):
    page(c, FULL, H)
    base = 1.0
    c.path([(X0, base), (X0 + 160 * UNIT, base)], color="ink", width=1.2)
    for v in range(0, 161, 10):
        c.path([(X0 + v * UNIT, base), (X0 + v * UNIT, base - (0.16 if v % 20 == 0 else 0.09))], color="ink", width=0.8)
        if v % 40 == 0:
            words(c, X0 + v * UNIT, base - 0.45, f"${v}$", "muted")
    words(c, 13.1, base - 0.45, "pm", "muted", "left")
    for y, name, v, text, order, colour in ((5.5, "ethane", 154, "154 pm", 1, "ink"), (3.95, "benzene", 139.7, "139.7 pm", 0, BRICK), (2.4, "ethene", 134, "134 pm", 2, OUT)):
        x = X0 + v * UNIT
        if order == 1:
            c.path([(X0, y), (x, y)], color=colour, width=3.0)
        elif order == 2:
            for s in (0.1, -0.1):
                c.path([(X0, y + s), (x, y + s)], color=colour, width=3.0)
        else:
            c.path([(X0, y + 0.1), (x, y + 0.1)], color=colour, width=3.0)
            c.path([(X0, y - 0.1), (x, y - 0.1)], color=colour, width=3.0, dash="dashed")
        for q in (X0, x):
            c.circle((q, y), 0.34, n=50, fill=tint("ink", 0.35), color="ink", width=1.0)
            c.text((q, y), "C", color="white")
        c.path([(x, y - 0.36), (x, base)], color=colour, width=0.6, dash="dotted")
        words(c, X0 - 0.65, y, name, colour, "left")
        words(c, (X0 + x) / 2, y + 0.42, text, colour)
