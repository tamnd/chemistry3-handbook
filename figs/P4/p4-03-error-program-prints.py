"""P4, Chapter 3, fig:hon-error-program-prints. What each uncertainty contains."""

from _p4_03 import BACK, FORWARD, FULL, HIDDEN, page, tint

from chb.figlib import figure

STEPS = ((0.0002, "the scatter around the curve", "the program", BACK), (0.0006, "and the gauge, and the end", "this run", HIDDEN),
         (0.0030, "and the difference between runs", "the constant at 55 °C", FORWARD))


@figure("p4-03-error-program-prints", size=(FULL, 2.0), kind="graph",
        alt="Three bars under each other. The program sees the scatter around the curve: 0.0002 per minute, a short bar. For this run the gauge and the end "
            "come in: 0.0006. For the constant at 55 °C the difference between runs comes in: 0.0030, a bar fifteen times as long as the first.")
def steps(c):
    page(c, FULL, 2.0)
    for i, (u, words, who, colour) in enumerate(STEPS):
        y, x0 = 4.05 - 1.65 * i, 4.2
        c.text((0.05, y), who, pos="right", gap=0, color=colour)
        w = u / 0.0030 * 7.4
        c.path([(x0, y - 0.27), (x0 + w, y - 0.27), (x0 + w, y + 0.27), (x0, y + 0.27)], closed=True, color=colour, width=0.8, fill=tint(colour, 0.6))
        c.label((x0 + w, y), f"{u:.4f}", pos="right", gap=4)
        c.text((x0, y + 0.55), words, pos="right", gap=0, color="muted")
    c.segment((4.2, 0.35), (4.2, 5.0), width=0.8)
