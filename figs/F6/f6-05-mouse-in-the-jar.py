"""F6, Chapter 5, fig:tpo-mouse. The minutes that each mouse was in the air, from Priestley 1775, pages 16 and 18."""

from _f6_05 import GREY, INK, SOURCE, figure, mouse, page, say, tint


@figure("f6-05-mouse-in-the-jar", size=(4.5, 2.2), aspect="auto", kind="graph",
        alt="A graph with minutes from 0 to 50 and three bars. A dashed grey bar of 15 minutes: common air, what Priestley "
            "expected. A blue bar of 30 minutes: new air, 8 March, taken out alive. A blue bar of 45 minutes: another mouse in the "
            "new air, died, perhaps of cold.")
def mouse_in_the_jar(c):
    page(c, 4.5, 2.2)
    x = lambda m: 0.55 + 10.3 * m / 50
    for m in range(0, 51, 10):
        c.segment((x(m), 0.86), (x(m), 1.02), color=GREY, width=1.0)
        say(c, x(m), 0.62, str(m), color=GREY)
    c.segment((x(0), 0.94), (x(50), 0.94), color=GREY, width=1.0)
    say(c, x(25), 0.2, "minutes in the glass", color=GREY)
    bars = ((4.35, 15, "common air: only expected", GREY), (2.9, 30, "new air, 8 March: taken out, alive", SOURCE), (1.45, 45, "new air, another mouse: died, perhaps of cold", SOURCE))
    for y, m, words, colour in bars:
        c.rounded_rect(x(0), y - 0.27, x(m), y + 0.27, 0.05, color=colour, width=1.1, dash="dashed" if colour == GREY else "solid", fill="white" if colour == GREY else tint(colour, 0.65))
        say(c, x(0) + 0.05, y + 0.55, words, pos="right", color=INK)
        say(c, x(m) + (0.45 if m != 30 else 1.35), y, str(m), color=colour, size="normalsize")
    mouse(c, x(30) + 0.42, 2.72, 0.42)
