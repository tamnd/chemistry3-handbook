"""Q2, Chapter 1, fig:pln-stop. A gate that was set before the walk."""
from _q2_01 import BACK, BAD, FULL, GOOD, HYBRID, INK, STRUT, box, card, figure, lines, page, tint


@figure("q2-01-stop-rule", size=(FULL, 2.6), kind="drawing",
        alt="A road from left to right. It begins with a sheet, written before the first run: go on if the test is within 1 kilojoule per mole. Then comes the test on butane and then a gate. A green arrow leads through the gate to the unknown molecule. "
            "A red arrow leads down to a box: stop, and say so. A grey dashed arrow goes back from the gate to other methods, with the words: allowed only if all tries are shown.")
def stop(c):
    page(c, FULL, 2.6)
    c.polygon([(0.3, 3.2), (13.2, 3.2), (13.2, 3.5), (0.3, 3.5)], color=None, fill=tint(INK, 0.8), layer=BACK)
    card(c, 0.25, 3.75, 3.65, 6.3, color=HYBRID, fill=tint(HYBRID, 0.93), width=1.2)
    lines(c, 1.95, 5.95, "written before", "the first run:", color=HYBRID)
    lines(c, 1.95, 4.95, "go on if the test is", "right to 1 kJ/mol,", "else stop")
    box(c, 4.4, 2.8, 7.1, 3.9, "test: butane", color=HYBRID, k=0.88)
    c.segment((8.4, 2.5), (8.4, 5.0), color="ink", width=2.4)
    c.segment((8.4, 4.6), (9.5, 5.6), color=GOOD, width=3.0)
    c.text((8.4, 5.35), STRUT + "gate", pos="left")
    c.arrow((8.7, 3.35), (10.3, 3.35), color=GOOD, width=2.2)
    c.text((9.6, 3.75), STRUT + "right", color=GOOD)
    box(c, 10.45, 2.8, 13.1, 3.9, "the unknown", "molecule", color=GOOD, k=0.88)
    c.arrow((8.4, 2.45), (8.4, 1.45), color=BAD, width=2.2)
    c.text((8.55, 2.0), STRUT + "wrong", color=BAD, pos="right")
    box(c, 6.9, 0.3, 9.9, 1.35, "stop, and say so", color=BAD, k=0.88)
    c.path([(6.75, 0.8), (5.75, 0.8), (5.75, 2.65)], color="muted", width=1.2, dash="dashed", arrow="->")
    lines(c, 5.55, 1.75, "another method: only", "if you show all tries", pos="left", color="muted")
