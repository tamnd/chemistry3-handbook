"""E1, Chapter 9, fig:scl-year. The stone in the water of one year of tea, for five towns."""

from _e1_09 import STONE, WATER_BAR, quad

from chb.figlib import FULL, figure, tint
from chb.figlib import physics as pl

LITRES, SHARE = 1.5, 0.30                      # litres in a day, and the part that falls out: both are inputs of the example
HARD = (50, 125, 175, 250, 350)                # mg of calcium carbonate in a litre, one for each class of the inspectorate
NAMES = ("soft", "slightly hard", "moderately hard", "hard", "very hard")
IN = [h * LITRES * 365 / 1000 for h in HARD]
OUT = [SHARE * g for g in IN]
assert [round(g) for g in IN] == [27, 68, 96, 137, 192] and [round(g) for g in OUT] == [8, 21, 29, 41, 57]


@figure("e1-09-year-in-the-kettle", size=(FULL, 2.7), kind="graph", aspect="auto",
        alt="Five pairs of bars for five waters of 50, 125, 175, 250 and 350 mg in a litre. The pale bars have the stone in the water of one "
            "year: 27, 68, 96, 137 and 192 grams. The dark bars have the part that stays in the kettle: 8, 21, 29, 41 and 57 grams.")
def year(c):
    pl.plot_frame(c, 0, 5, 0, 210, x="", y="\\text{in one year}", yunit="g", xticks=(), yticks=(0, 50, 100, 150, 200))
    for k, (h, name, a, b) in enumerate(zip(HARD, NAMES, IN, OUT)):
        quad(c, k + 0.12, 0, k + 0.5, a, color=WATER_BAR, width=0.8, fill=tint(WATER_BAR, 0.75))
        quad(c, k + 0.5, 0, k + 0.88, b, color=STONE, width=0.8, fill=tint(STONE, 0.35))
        c.text((k + 0.31, a), f"{a:.0f}", pos="above", gap=2)
        c.text((k + 0.69, b), f"{b:.0f}", pos="above", gap=2)
        c.text((k + 0.5, 0), f"{h} mg/L", pos="below", tick=True, gap=4)
        c.text((k + 0.5, 0), name, pos="below", tick=True, gap=15, color="mutedtext")
    c.text((0.15, 196), "in the water", pos="right", gap=12)
    quad(c, 0.12, 188, 0.27, 204, color=WATER_BAR, width=0.8, fill=tint(WATER_BAR, 0.75))
    c.text((0.15, 168), "in the kettle, if 30 percent falls out", pos="right", gap=12)
    quad(c, 0.12, 160, 0.27, 176, color=STONE, width=0.8, fill=tint(STONE, 0.35))
