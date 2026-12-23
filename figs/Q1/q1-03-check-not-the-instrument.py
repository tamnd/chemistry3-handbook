"""Q1, Chapter 3, fig:ope-check-not-the-instrument. Three sentences about the limit, one of which follows from the law."""

from _q1_03 import INK, KINETIC, PLUS, REAL, W95, page, text, tint

from chb.figlib import FILL, figure

H = 2.35
SAID = ((KINETIC, ("The lamp kicks the", "electron. A weaker lamp", "would help.")),
        (PLUS, ("In no state do both", "lists of results have", "a small spread.")),
        (REAL, ("With a better lens", "both would be sharp", "one day.")))


@figure("q1-03-check-not-the-instrument", size=(W95, H), kind="drawing",
        alt="Three people, each with a speech bubble. The first says: the lamp kicks the electron, a weaker lamp would help. The second says: in no state do both lists of results have a small spread. The third says: with a better "
            "lens both would be sharp one day.")
def three(c):
    page(c, W95, H)
    for i, (col, lines) in enumerate(SAID):
        x0 = 0.15 + 4.26 * i
        x = x0 + 2.0
        c.rounded_rect(x0, 3.1, x0 + 4.0, 5.65, 0.2, color=col, fill=tint(col, 0.92), width=1.1, layer=FILL)
        c.path([(x - 0.2, 3.1), (x - 0.05, 2.65), (x + 0.2, 3.1)], color=col, fill=tint(col, 0.92), width=1.1)
        c.segment((x - 0.19, 3.1), (x + 0.19, 3.1), color=tint(col, 0.92), width=1.8)
        for k, w in enumerate(lines):
            text(c, x, 5.0 - 0.6 * k, w, INK)
        c.circle((x, 1.95), 0.42, n=48, color=INK, fill=tint(col, 0.6), width=1.0)
        c.path([(x - 0.95, 0.55), (x - 0.85, 1.05), (x - 0.5, 1.36), (x, 1.44), (x + 0.5, 1.36), (x + 0.85, 1.05), (x + 0.95, 0.55)], closed=True, color=INK, fill=tint(col, 0.6), width=1.0)
        text(c, x, 0.9, str(i + 1), INK, size="normalsize")
