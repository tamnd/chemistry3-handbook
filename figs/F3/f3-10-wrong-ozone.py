"""F3, Chapter 10, fig:odd-ozone. What the satellite and the station at the South Pole said in October 1983 (Pukelsheim 1990, page 541)."""

from _f3_10 import FAR, READ, tint

from chb.figlib import FULL, figure


@figure("f3-10-wrong-ozone", size=(FULL, 1.9), kind="graph",
        alt="A number line for ozone from 0 to 350 Dobson units with a dashed limit at 180. Upper row, the satellite: a shaded bar from 0 to 180, "
            "marked and kept. Lower row, the station at the South Pole: a ring at 300, taken as good and in truth an error.")
def wrong_ozone(c):
    def x(v):
        return 0.03 * v
    c.polygon([(x(0), 1.45), (x(180), 1.45), (x(180), 1.95), (x(0), 1.95)], fill=tint(FAR, 0.75), color=FAR, width=0.7)
    c.text((x(90), 1.7), "below 180", pos="center", color=FAR)
    c.text((x(180), 1.7), "marked by the program, and true", pos="right", color=FAR, gap=6)
    c.text((x(0), 1.7), "satellite", pos="left", gap=8)
    c.point((x(300), 0.75), color=READ, hollow=True, r=3.2)
    c.label((x(300), 0.75), "300", pos="right", color=READ, gap=5)
    c.text((x(300), 0.75), "no mark, and an error", pos="left", color=READ, gap=8)
    c.text((x(0), 0.75), "South Pole", pos="left", gap=8)
    c.segment((x(180), 0.2), (x(180), 2.3), dash="dashed", width=0.8)
    c.text((x(180), 2.3), "limit of the program", pos="above", gap=2)
    c.segment((x(0), 0.2), (x(350), 0.2), width=0.6)
    for t in range(0, 351, 50):
        c.tick((x(t), 0.2))
        c.label((x(t), 0.2), str(t), pos="below", size="footnotesize", tick=True)
    c.text((x(175), -0.6), "ozone above one place, in Dobson units", pos="center", gap=0)
