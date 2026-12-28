"""E4, Chapter 9, Section 9.5: two ways of the carbon, three minerals against the temperature, the loop of the thermostat, two scales of time, and the check on four changes."""

import math

# names
from _e4_wea import AIR, BLUE, CALC, FULL, GREY, LINE, METAL, PLAG, RIGHT, ROCK, W, WRONG, FILL, MARK, arrow, card, cloud, curve, faster, figure, grid, page, panel, plot, rect, says, tint, words
# end


@figure("e4-09-calcite-gives-it-back", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="Two panels. Limestone on land takes one carbon dioxide from the air, and shells in the sea give one back. A silicate takes two, the shells give one back, and one stays as limestone at the bottom of the sea.")
def back(c):
    page(c, FULL, 2.6)
    for x0, title, rock, colour, up, end, last in ((0.2, "limestone on land", "limestone", CALC, "1", "0", "nothing new"), (6.9, "a silicate on land", "silicate", PLAG, "2", "1", "new limestone")):
        x1 = x0 + 6.35
        panel(c, x0, 0.2, x1, 6.45, r"\textbf{" + title + "}")
        cloud(c, x0 + 3.2, 4.95, 1.15)
        words(c, x0 + 3.3, 5.0, r"$\mathrm{CO_2}$ of the air")
        rect(c, x0 + 0.3, 1.0, x0 + 2.2, 2.7, colour=colour, width=1.2, fill=tint(colour, 0.6), layer=FILL)
        words(c, x0 + 1.25, 1.85, rock)
        rect(c, x0 + 3.9, 1.0, x1 - 0.3, 2.7, colour=BLUE, width=1.0, fill=tint(BLUE, 0.85), layer=FILL)
        words(c, x0 + 4.97, 2.1, "shells in")
        words(c, x0 + 4.97, 1.7, "the sea")
        arrow(c, x0 + 2.25, 4.45, x0 + 1.35, 2.85, colour=METAL)
        words(c, x0 + 1.25, 3.75, up)
        arrow(c, x0 + 2.3, 1.85, x0 + 3.8, 1.85, colour=BLUE)
        words(c, x0 + 3.05, 2.2, "river", colour="mutedtext")
        arrow(c, x0 + 5.0, 2.85, x0 + 4.2, 4.45, colour=METAL)
        words(c, x0 + 5.05, 3.75, "1")
        rect(c, x0 + 3.9, 0.55, x1 - 0.3, 0.95, colour=CALC if end == "1" else GREY, width=1.0, fill=tint(CALC, 0.45) if end == "1" else None, layer=FILL)
        words(c, x0 + 3.75, 0.73, last + (", 1" if end == "1" else ""), pos="left")


E = {m: ROCK[m]["E_neutral"] for m in ("quartz-fast", "quartz-slow", "andesine", "anorthite")}
assert E["andesine"] == 57.4 and 17 < E["anorthite"] < 18.5 and all(86 < E[q] < 92 for q in ("quartz-fast", "quartz-slow"))
QUARTZ_E = 90.0
assert [round(100 * (faster(e, 16, 15) - 1)) for e in (QUARTZ_E, E["andesine"], E["anorthite"])] == [14, 9, 3]


@figure("e4-09-warmer-is-faster", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="Three curves from 0 to 30 degrees Celsius, all equal to 1 at 15 degrees. At 30 degrees quartz is at 6.4, andesine at 3.3 and anorthite at 1.4.")
def warmer(c):
    page(c, FULL, 2.6)
    at = plot(c, (1.4, 1.35, 10.6, 5.4), (0, 30), (0, 7), (0, 5, 10, 15, 20, 25, 30), (0, 1, 2, 3, 4, 5, 6, 7), "temperature in °C", "rate, set to 1 at 15 °C", grid=True)
    for e, name, colour in ((QUARTZ_E, "quartz, 90 kJ/mol", GREY), (E["andesine"], "andesine, 57", PLAG), (E["anorthite"], "anorthite, 18", "#1E5B8A")):
        curve(c, at, lambda t: faster(e, t, 15), 0, 30, colour=colour, width=2.2)
        x, y = at(30, faster(e, 30, 15))
        words(c, 10.65, y, name if len(name) < 14 else ["quartz,", "90 kJ/mol"], pos="right")
    assert [round(faster(e, 30, 15), 1) for e in (QUARTZ_E, E["andesine"], E["anorthite"])] == [6.4, 3.3, 1.4]
    x, y = at(15, 1)
    c.polygon([(x - 0.09, y - 0.09), (x + 0.09, y - 0.09), (x + 0.09, y + 0.09), (x - 0.09, y + 0.09)], fill="ink", color="ink", width=0.6, layer=MARK)
    says(c, W - 0.2, 0.4, "computed")


def sign(c, x, y, plus):
    """A plus or a minus in a small circle."""
    colour = RIGHT if plus else WRONG
    c.circle((x, y), 0.24, fill=tint(colour, 0.85), color=colour, width=1.2, layer=MARK)
    c.segment((x - 0.12, y), (x + 0.12, y), color=colour, width=2.0, layer=MARK)
    if plus:
        c.segment((x, y - 0.12), (x, y + 0.12), color=colour, width=2.0, layer=MARK)


@figure("e4-09-slow-thermostat", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="A loop of four cards. More carbon dioxide gives a warmer Earth with a plus, this gives more rain and quicker reactions with a plus, this gives more weathering of silicates with a plus, and this gives less carbon dioxide with a minus. Volcanoes add carbon dioxide from outside.")
def loop(c):
    page(c, FULL, 2.7)
    cards = {"gas": (3.9, 4.9, 6.9, 6.1, [r"$\mathrm{CO_2}$", "in the air"], AIR), "warm": (9.7, 4.9, 12.9, 6.1, ["warmth", "of the Earth"], "#B45309"),
             "rain": (9.7, 1.2, 12.9, 2.4, ["rain, and speed", "of reactions"], BLUE), "rock": (3.9, 1.2, 6.9, 2.4, ["weathering", "of silicates"], PLAG)}
    for x0, y0, x1, y1, t, colour in cards.values():
        card(c, x0, y0, x1, y1, t, colour=colour)
    arrow(c, 7.0, 5.5, 9.6, 5.5, colour=LINE)
    sign(c, 8.3, 5.95, True)
    arrow(c, 11.3, 4.8, 11.3, 2.5, colour=LINE)
    sign(c, 11.75, 3.65, True)
    arrow(c, 9.6, 1.8, 7.0, 1.8, colour=LINE)
    sign(c, 8.3, 2.25, True)
    arrow(c, 5.4, 2.5, 5.4, 4.8, colour=LINE)
    sign(c, 4.95, 3.65, False)
    card(c, 0.2, 5.0, 2.4, 6.0, ["volcanoes"], colour=WRONG)
    arrow(c, 2.45, 5.5, 3.8, 5.5, colour=LINE)
    sign(c, 3.05, 5.95, True)
    card(c, 0.2, 1.3, 2.4, 2.3, ["limestone", "in the sea"], colour=CALC)
    arrow(c, 3.8, 1.8, 2.45, 1.8, colour=LINE)
    sign(c, 3.05, 2.25, True)
    words(c, 8.35, 3.65, ["one minus:", "a brake"], colour="mutedtext")
    says(c, W - 0.2, 0.4, "drawn")


@figure("e4-09-two-time-scales", size=(FULL, 2.3), aspect="auto", kind="graph",
        alt="A line with powers of ten from 1 year to 1 million years. What people plan, 1 to 100 years, lies at the left. The sea takes up three quarters in 200 to 1800 years. The thermostat takes about 80,000 to 105,000 years in a model of 2025, and 200,000 to 400,000 years in older models.")
def scales(c):
    page(c, FULL, 2.3)
    x0, x1, y = 0.9, W - 0.9, 1.6

    def px(t):
        return x0 + (x1 - x0) * math.log10(t) / 6

    for p, name in enumerate(("1", "10", "100", "1000", "10,000", "100,000", "1 million")):
        c.segment((px(10**p), y - 0.1), (px(10**p), y + 0.1), width=1.0)
        words(c, px(10**p), y - 0.4, name)
    c.segment((x0, y), (x1, y), width=1.2)
    words(c, x0 - 0.5, 0.55, "years", pos="right", colour="mutedtext")
    for a, b, h, colour, t in ((1, 100, 2.2, METAL, ["what people plan"]), (200, 1800, 3.1, BLUE, ["the sea takes up", "three quarters"]), (80000, 105000, 2.2, CALC, ["thermostat,", "model of 2025"]), (200000, 400000, 3.7, RIGHT, ["thermostat,", "older models"])):
        rect(c, px(a), h, px(b), h + 0.35, colour=colour, width=1.1, fill=tint(colour, 0.55), layer=FILL)
        words(c, (px(a) + px(b)) / 2, h + 0.65 + 0.2 * (len(t) - 1), t)
    says(c, W - 0.2, 0.55, "model, and our mark for plans")


@figure("e4-09-check-brake-or-not", size=(FULL, 2.0), aspect="auto", kind="drawing",
        alt="A table with four changes: a cold winter; a hundred years of coal, oil and gas; volcanoes give twice as much for a million years; the Sun grows brighter over a hundred million years. The column for the answer is empty.")
def brake(c):
    page(c, FULL, 2.0)
    rows = [("the change", "Does the brake answer in time?"), ("a cold winter", None), ("a hundred years of coal, oil and gas", None), ("volcanoes give twice as much for a million years", None), ("the Sun grows brighter over 100 million years", None)]
    grid(c, 0.2, 2.54 * 2.0 - 0.2, (7.9, 5.1), rows, height=0.88, bold=False)
