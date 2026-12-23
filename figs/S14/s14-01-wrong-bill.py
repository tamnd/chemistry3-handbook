"""S14, Chapter 1, fig:tie-wrong-bill. The bill of a reader who thinks that breaking gives energy, beside the right one."""

from _s14_01 import BREAK_WATER, MAKE_WATER, MARK, PULL, PUSH, page, panel, steps

from chb.figlib import FULL, figure


@figure("s14-01-wrong-bill", size=(FULL, 2.7), kind="energy-profile",
        alt="Two bills for one flame. In the wrong one breaking goes 14.2 eV down and making goes 19.2 eV up, so the end lies 5.0 eV above the start, and the "
            "flame would have to take in heat. In the right one breaking goes up and making goes down, the end lies 5.0 eV below the start, and the flame is hot.")
def wrong(c):
    page(c, FULL, 2.7)
    for k, (s, head, end, words) in enumerate(((-1, "wrong: breaking gives", "+5.0", "a flame that cools"), (1, "right: breaking costs", "-5.0", "a flame that is hot"))):
        x = 0.2 + 6.75 * k
        panel(c, x, 0.05, x + 6.35, 6.75)
        y, u = (4.65 if s < 0 else 2.3), 0.2
        a, b = s * BREAK_WATER, -s * MAKE_WATER
        lv = steps(c, x + 0.75, y, (("", a, PUSH), ("", b, PULL)), u, w=1.5, gap=0.35)
        c.segment((x + 0.15, y), (x + 0.75, y), color="ink", width=1.0)
        c.path([(x + 0.75, y), (x + 5.3, y)], color="muted", width=0.6, dash="dashed")
        c.text((x + 3.17, 6.35), rf"\textbf{{{head}}}", pos="center", color=PUSH if s < 0 else MARK)
        z = y + u * lv[2]
        c.arrow((x + 5.0, y), (x + 5.0, z), color=MARK, width=1.5)
        c.label((x + 5.05, (y + z) / 2), end, pos="right", color=MARK)
        c.text((x + 3.17, 0.42), words, pos="center")
        c.text((x + 1.5, y + s * -0.05), "break", pos="above" if s < 0 else "below", color=PUSH)
        c.text((x + 3.35, z), "make", pos="above" if s < 0 else "below", color=PULL)
