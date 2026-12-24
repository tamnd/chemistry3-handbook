"""F6, Chapter 5, fig:tpo-check-ice. Three fuels: the heat from the ice of 1789 as a bar and the value of today as a line across it."""

from _f6_05 import GREY, ICE_OF, INK, MELT, NOW, SOURCE, TODAY, WIDE, box, figure, page, say, tint

assert round(MELT * ICE_OF["charcoal"], 1) == 32.2 and round(MELT * ICE_OF["hydrogen"], 1) == 98.7


@figure("f6-05-check-ice", size=(WIDE, 2.25), aspect="auto", kind="graph",
        alt="Three bars from the left, heat in kilojoules per gram. Charcoal: 32.2, and the line of today at 32.8, just behind its "
            "end. Hydrogen: 98.7, and the line of today far behind it at 141.8. Phosphorus: a bar without a number, and the line of "
            "today at 24.3 crosses it well before its end.")
def check_ice(c):
    page(c, WIDE, 2.25)
    x = lambda q: 2.35 + 7.6 * q / 150
    c.segment((x(0), 0.95), (x(150), 0.95), color=GREY, width=1.0)
    for q in (0, 50, 100, 150):
        c.segment((x(q), 0.86), (x(q), 1.04), color=GREY, width=1.0)
        say(c, x(q), 0.6, str(q), color=GREY)
    say(c, x(75), 0.2, "kJ/g", color=GREY)
    for k, name in enumerate(("charcoal", "hydrogen", "phosphorus")):
        y, q = 4.6 - 1.35 * k, MELT * ICE_OF[name]
        box(c, x(0), y - 0.3, x(q), y + 0.3, tint(SOURCE, 0.65), SOURCE, 1.1)
        c.segment((x(NOW[name]), y - 0.48), (x(NOW[name]), y + 0.48), color=TODAY, width=2.4)
        say(c, 0.1, y, name, pos="right", size="normalsize")
        if name != "phosphorus":
            say(c, (x(0) + x(q)) / 2, y, f"{q:.1f}", color=INK)
        say(c, x(NOW[name]) + (0.12 if name != "phosphorus" else 0), y + (0.1 if name == "hydrogen" else 0.65 if name == "phosphorus" else 0.1), f"{NOW[name]:.1f}",
            pos="center" if name == "phosphorus" else "right", color=TODAY)
