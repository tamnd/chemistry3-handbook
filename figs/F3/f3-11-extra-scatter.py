"""F3, Chapter 11, fig:man-extra-scatter. The six institutes before and after a common extra scatter."""

from _f3_11 import IN, OUT, PCB, join, tint

from chb.figlib import FULL, figure


@figure("f3-11-extra-scatter", size=(FULL, 2.4), kind="graph",
        alt="Two graphs with the six institutes. On the left the bars are as stated and chi squared is 68. On the right each bar has grown to "
            "about 1.5 to each side, the level line has moved from 33.3 to 33.6 with a wider band, and all bars reach it or come close; chi "
            "squared is 5.")
def extra_scatter(c):
    def y(v):
        return 2.0 * (v - 30) / 8
    for k, extra in enumerate((0.0, 1.4)):
        x0 = 3.45 * k
        m, u, chi, _ = join(PCB, extra)
        c.polygon([(x0, y(m - u)), (x0 + 2.75, y(m - u)), (x0 + 2.75, y(m + u)), (x0, y(m + u))], fill=tint(OUT, 0.78), color=tint(OUT, 0.78), width=0.2)
        c.segment((x0, y(m)), (x0 + 2.75, y(m)), color=OUT, width=1.0)
        c.segment((x0, y(30)), (x0, y(38)), width=0.6)
        for t in range(30, 39, 2):
            c.tick((x0, y(t)), direction=(1, 0))
            c.label((x0, y(t)), str(t), pos="left", size="footnotesize", tick=True, gap=3)
        for i, (name, v, s) in enumerate(PCB):
            x = x0 + 0.3 + 0.44 * i
            long = (s * s + extra * extra) ** 0.5
            for half, color, w in ((long, tint(IN, 0.4), 1.2), (s, IN, 1.8)):
                c.segment((x, y(v - half)), (x, y(v + half)), color=color, width=w)
                for e in (-half, half):
                    c.segment((x - 0.07, y(v + e)), (x + 0.07, y(v + e)), color=color, width=1.1)
            c.point((x, y(v)), color=IN, r=2.6)
            c.text((x, y(30) - 0.1 - 0.19 * (i % 2)), name, pos="center", size="footnotesize")
        c.label((x0 + 1.4, y(38)), rf"\chi^2 = {chi:.0f},\quad \overline{{x}} = {m:.1f} \pm {u:.1f}", pos="above", gap=3)
