"""M2, Chapter 14, fig:flp-lab-sheet. The sheet for the data lab: three axes with squares, and the first and the last point of each row. Data: quartz-cells."""

from _m2_14 import COLD, FULL, HOT, figure, page, pl, records, say


@figure("m2-14-lab-volume-of-quartz", size=(FULL, 3.3), kind="graph",
        alt="A sheet with squares. Along the bottom the temperature from 0 to 850 degrees Celsius, upward percent from 99.5 to 105. At 25 degrees all three rows begin at 100. "
            "At 805 degrees the last points stand at 100.9 for the height c, 101.7 for the edge a and 104.4 for the volume. All other points are missing.")
def sheet(c):
    page(c, FULL, 3.3)
    f = pl.Frame(c, (0, 850), (99.5, 105), box=(1.6, 1.4, 12.3, 7.4))
    f.axes(x="", y="", xticks=[0, 100, 200, 300, 400, 500, 600, 700, 800], yticks=[100, 101, 102, 103, 104, 105], grid=False)
    for t in range(0, 851, 50):
        c.segment(f(t, 99.5), f(t, 105), color="muted", width=0.7 if t % 100 == 0 else 0.35)
    for k in range(12):
        y = 99.5 + 0.5 * k
        c.segment(f(0, y), f(850, y), color="muted", width=0.7 if k % 2 else 0.35)
    first, last = records()[0], records()[-1]
    say(c, 0.4, 7.95, "percent of the value at 25 °C", pos="right")
    say(c, 6.95, 0.45, "temperature in °C")
    c.point(f(25, 100), color="ink", r=3.6)
    for key, ink, name in (("volume", HOT, r"$V$"), ("a", COLD, r"$a$"), ("c", "ink", r"$c$")):
        p = f(last["kelvin"] - 273, 100 * last[key] / first[key])
        c.point(p, color=ink, r=3.6)
        say(c, 12.65, p[1], name, color=ink)
