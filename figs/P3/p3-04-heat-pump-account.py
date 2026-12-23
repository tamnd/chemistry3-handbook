"""P3, Chapter 4, fig:one-heat-pump-account. One joule of work in a perfect heat pump, and in an electric heater."""

from _p3_04 import BIG, GREY, bath, machine, page, say
from _p3_border import balance

from chb.figlib import FULL, figure

H = 2.7
GAIN = 308.15 / 35
assert f"{GAIN:.2f}" == "8.80"
balance([GAIN - 1, 1, -GAIN], 0)


@figure("p3-04-heat-pump-account", size=(FULL, H), kind="drawing",
        alt="Left: a perfect heat pump takes 7.80 joules of heat from air of 0 degrees and 1 joule of work, and gives 8.80 joules of heat to the house at 35 degrees. "
            "Right: an electric heater turns 1 joule of work into 1 joule of heat for the house, and nothing comes from outside.")
def pump(c):
    page(c, FULL, H)
    for x, words, crossed, name in ((0.05, "heat pump", {"qh": -GAIN, "qc": GAIN - 1, "w": 1}, "pump"), (7.0, "electric heater", {"qh": -1, "w": 1}, "heater")):
        w = 6.4
        say(c, x + w / 2, 6.55, words)
        bath(c, x, x + w, 5.8, "house, 35 °C", True)
        bath(c, x, x + w, 0.4, "air outside, 0 °C", False)
        machine(c, x + 2.7, 3.1, 5.49, 0.71, **crossed, full=GAIN, r=0.68, broad=0.5, reach=1.9, tight=True, digits=2, words=name,
                names=[f"{abs(crossed[q]):.2f} J" if q in crossed and abs(crossed[q]) != 1 else "1 J" for q in ("qh", "qc", "w")])
        if name == "heater":
            say(c, x + 2.7, 1.45, "nothing", "mutedtext")
    c.segment((BIG / 2, 0.2), (BIG / 2, 6.7), color=GREY, width=0.5, dash="dashed")
