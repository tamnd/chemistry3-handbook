"""M1, Chapter 2, fig:gnt-problem-tubes. Two columns of water with a scale in centimetres."""

from _m1_02 import CHAIN, FULL, GREY, LIQUID, bold, figure, page, rect, say, tube


@figure("m1-02-problem-two-tubes", size=(FULL, 2.6), aspect="auto", kind="apparatus",
        alt="Two upright tubes on two vessels with a scale between them from 0 to 6 centimetres. In tube A the liquid stands at 5.0 centimetres, in tube B at 2.0 centimetres.")
def tubes(c):
    page(c, FULL, 2.6)
    base, cm = 1.35, 0.78
    for x, name, h in ((4.3, "A", 5.0), (9.0, "B", 2.0)):
        rect(c, x - 1.1, 0.3, x + 1.1, base, GREY, LIQUID, 1.4)
        tube(c, x, base, base + 6.2 * cm, base + h * cm, 0.55)
        say(c, x, 0.82, bold(name), size="small")
    for k in range(13):
        y = base + k * cm / 2
        c.segment((6.3, y), (6.95 if k % 2 == 0 else 6.65, y), color=GREY, width=1.0)
        if k % 2 == 0:
            say(c, 7.1, y, str(k // 2), pos="right", color=GREY)
    c.segment((6.3, base), (6.3, base + 6 * cm), color=GREY, width=1.0)
    for x0, x1, h in ((4.65, 6.25, 5.0), (7.45, 8.65, 2.0)):
        c.segment((x0, base + h * cm), (x1, base + h * cm), color=CHAIN, width=0.9, dash="dashed")
    say(c, 6.65, base + 6 * cm + 0.35, "cm", color=GREY)
