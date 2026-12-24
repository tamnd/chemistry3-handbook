"""I2, Chapter 1, fig:wer-green. The green bromide in 500 litres: the needle climbs while the colour changes."""

from _i2_01 import page, readings, value

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

COLOURS = "real"
STAGES = (("#9ED8AE", "light green"), ("#F4F4F0", "almost no colour"), ("#F0A8BC", "rose"))


@figure("i2-01-green-turns-pink", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="A graph of the molar conductivity of the green bromide against the minutes. It rises from 190.6 at the first reading to 288.0 after "
            "5 minutes, 325.5 after 10, 340.7 after 15, 347.8 after 20 and 363.5 after 40. The end value 379.6 stands at the right without a "
            "time. Dashed lines mark two, three and four ions. On the right, three glasses one below the other: light green, almost no colour, rose.")
def green_turns_pink(c):
    page(c, FULL, 3.0)
    data = readings()[1]["Bromopraseokobaltbromid"]
    end = value("Bromopraseokobaltbromid", 500, "end")
    assert [v for _, v in data] == [190.6, 288.0, 325.5, 340.7, 347.8, 363.5] and end == 379.6
    g = ph.Frame(c, (0, 50), (0, 450), box=(1.3, 1.1, 9.4, 7.0))
    g.axes("", "", "", "", xticks=range(0, 41, 10), yticks=range(0, 401, 100), over=0.12)
    for words, level in (("two ions", value("Karbonatotetraminkobaltbromid", 500)),
                         ("three ions", (value("Kaliumplatochlorid", 500) + value("Bromopurpureokobaltbromid", 500)) / 2),
                         ("four ions", value("Luteokobaltbromid", 500))):
        c.segment(g(0, level), g(50, level), color="#64748B", width=1.0, dash="dashed")
        c.text(g(50, level) + (0.12, 0), words, pos="right", gap=0, color="muted")
    c.path([g(t, v) for t, v in data], color="#1D4ED8", width=1.4)
    for t, v in data:
        c.circle(g(t, v), 0.1, fill="#1D4ED8", color="#1D4ED8", width=0.5)
        c.text(g(t, v) + (0.18, -0.26), f"{v:.1f}", pos="right", gap=0, color="#1D4ED8")
    p = g(48, end)
    c.circle(p, 0.1, fill="white", color="#1D4ED8", width=1.3)
    c.text((p[0] - 0.1, p[1] - 0.85), f"end: {end:.1f}", pos="center", gap=0, color="#1D4ED8")
    c.text((5.3, 0.3), "minutes after the first reading", gap=0)
    c.text((0.2, 7.3), r"$\mu$ in 500 litres", pos="right", gap=0)
    for k, (hue, words) in enumerate(STAGES):
        y = 5.0 - 1.85 * k
        x = 11.5
        c.polygon([(x, y), (x + 0.9, y), (x + 0.9, y + 0.95), (x, y + 0.95)], fill=hue, color=None, width=0)
        c.path([(x, y + 1.25), (x, y), (x + 0.9, y), (x + 0.9, y + 1.25)], width=1.2)
        c.text((x + 0.45, y - 0.3), rf"\strut {words}", gap=0)
