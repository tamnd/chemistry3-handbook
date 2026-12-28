"""E3, Chapter 4, fig:egg-juice. The mass that blocks of beef lose at four temperatures. The data are from vaskoska2020."""

from _e3_04 import BACK, DARK, FULL, GREY, MEASURED, PROTEIN, Plot, figure, page, table, tint

MEAN = (9.9, 19.3, 30.2, 37.1)


@figure("e3-04-juice-against-temperature", size=(FULL, 3.3), aspect="auto", kind="graph",
        alt="Lost mass in percent against temperature. Dots at 50, 60, 70 and 80 degrees Celsius: 9.9, 19.3, 30.2 and 37.1 percent, "
            "in a grey band about 7 to 13 percent wide. Below, three bars: myosin opens from 40 to 60 degrees, collagen shrinks at "
            "about 64 and actin opens from 66 to 73.")
def juice(c):
    rows = table("cooking-loss", "beef")
    groups = {t: [float(r["mass_lost_percent"]) for r in rows if float(r["temperature_c"]) == t] for t in (50, 60, 70, 80)}
    assert all(len(g) == 6 and abs(sum(g) / 6 - m) < 0.06 for g, m in zip(groups.values(), MEAN, strict=True))
    page(c, FULL, 3.3)
    p = Plot(c, (1.4, 2.95, 13.0, 7.75), (38, 84), (0, 45))
    p.axes((), range(0, 41, 10), ylabel="mass lost / percent")
    c.polygon([p.at(t, min(g)) for t, g in groups.items()] + [p.at(t, max(g)) for t, g in reversed(groups.items())], color=None, fill="#E5E7EB", layer=BACK)
    p.points(list(groups), MEAN, GREY, 1.2)
    p.dots(list(groups), MEAN, 3.4, MEASURED)
    for t, m in zip(groups, MEAN, strict=True):
        p.text(t + 0.6, m - 3.4, f"{m}", pos="right")
    p.show("lowest to highest group", (51, 32), 62, 24, pos="left")
    q = Plot(c, (1.4, 1.15, 13.0, 2.75), (38, 84), (0.6, 3))
    q.axes(range(40, 81, 10), xlabel="temperature / °C", left=False)
    for a, b, y, name, color, k in ((40, 60, 2.45, "myosin opens", PROTEIN, 0.7), (63, 65, 1.45, "collagen shrinks", GREY, 0.4), (66, 73, 2.45, "actin opens", DARK, 0.5)):
        (x0, y0), (x1, y1) = q.at(a, y - 0.36), q.at(b, y + 0.36)
        c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color=color, fill=tint(color, k), width=0.9)
        if name.startswith("myosin"):
            q.text((a + b) / 2, y, name)
        else:
            q.text(b + 0.6, y, name, pos="right")
