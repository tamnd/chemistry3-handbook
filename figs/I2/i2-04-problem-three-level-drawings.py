"""I2, Chapter 4, fig:cfs-three-drawings. Three drawings of the levels of a tetrahedral complex of one metal ion."""

from _i2_04 import AIMS, BETWEEN, page, panel

from chb.figlib import FULL, figure


@figure("i2-04-problem-three-level-drawings", size=(FULL, 2.2), aspect="auto", kind="energy-profile",
        alt="Three drawings of levels with a dashed line for the mean. J: three levels above the line at two parts and two below it at three parts. K: two levels above and three below. L: "
            "three levels above and two below, at the same distance from the line.")
def problem_three_level_drawings(c):
    page(c, FULL, 2.2)
    for k, (title, up, down) in enumerate((("J", (3, 2.0), (2, 3.0)), ("K", (2, 3.0), (3, 2.0)), ("L", (3, 2.5), (2, 2.5)))):
        x0 = 0.1 + 4.45 * k
        panel(c, x0, 0.1, x0 + 4.3, 5.45)
        c.text((x0 + 0.35, 5.05), rf"\textbf{{{title}}}", gap=0)
        x, y, s = x0 + 2.15, 2.6, 0.62
        c.segment((x0 + 0.4, y), (x0 + 3.9, y), color="muted", width=0.8, dash="dashed")
        for (n, part), sign in ((up, 1), (down, -1)):
            h = y + sign * s * part
            for j in range(n):
                a = x + (j - n / 2) * 0.72 + 0.06
                c.segment((a, h), (a + 0.6, h), color=AIMS if n == 3 and k != 1 or n == 2 and k == 1 else BETWEEN, width=2.2)
            c.arrow((x0 + 0.8, y), (x0 + 0.8, h), color="muted", width=0.8)
            c.text((x0 + 0.65, (y + h) / 2), {2.0: "2", 3.0: "3", 2.5: "2.5"}[part], pos="left", gap=0, color="muted")
