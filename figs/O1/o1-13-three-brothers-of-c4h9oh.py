"""O1, Chapter 13, fig:oxy-brothers. Three alcohols C4H9OH with a strong acid that brings bromide: the way and the speed."""

from _o1_13 import CENTRE, IN, OUT, arrow, lines, page, panel, shape, tint, words

from chb.figlib import FULL, figure

H = 3.5
THREE = (("primary", "butan-1-ol", "1-bromobutane", ["one step:", "bromide pushes", "water out"], ["slow, with heat"], 1),
         ("secondary", "butan-2-ol", "2-bromobutane", ["both ways", "at the same time"], ["in between"], 2),
         ("tertiary", "2-methylpropan-2-ol", "2-bromo-2-methylpropane", ["two steps:", "water goes, and", "a cation remains"], ["fast"], 4))


@figure("o1-13-three-brothers-of-c4h9oh", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Three columns. Butan-1-ol, a primary alcohol, goes in one step to 1-bromobutane, slowly and with heat. Butan-2-ol, a secondary one, goes both ways to "
            "2-bromobutane, with a speed in between. 2-Methylpropan-2-ol, a tertiary one, goes over a cation in two steps to 2-bromo-2-methylpropane, fast.")
def three_brothers(c):
    page(c, FULL, H)
    for k, (kind, start, end, how, speed, bars) in enumerate(THREE):
        x = 2.25 + 4.48 * k
        words(c, x, 8.45, kind, CENTRE)
        shape(c, start, x, 7.35)
        words(c, x, 6.3, start)
        arrow(c, (x, 5.95), (x, 5.45))
        panel(c, x - 1.75, 3.65, x + 1.75, 5.35, CENTRE)
        lines(c, x, 4.5, how)
        arrow(c, (x, 3.55), (x, 3.05))
        shape(c, end, x, 2.3)
        words(c, x, 1.25, end)
        for j in range(4):
            c.polygon([(x - 0.86 + 0.44 * j, 0.62), (x - 0.46 + 0.44 * j, 0.62), (x - 0.46 + 0.44 * j, 0.82), (x - 0.86 + 0.44 * j, 0.82)],
                      fill=OUT if j < bars else tint("muted", 0.8), color=None)
        lines(c, x, 0.27, speed, OUT)
        if k:
            c.segment((x - 2.24, 0.2), (x - 2.24, 8.6), color="light", width=0.8)
