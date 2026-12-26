"""F7, Chapter 9, fig:see-opening. Infrared light from the ground meets nitrogen, oxygen and carbon dioxide."""

from _f7 import page
from _f7_08 import SHAKE, square, tint
from _f7_09 import INFRARED, formula, pair, wave

from chb.figlib import FULL, figure


@figure("f7-09-opening-heat-through-air", size=(FULL, 2.7), kind="drawing",
        alt="Three waves of infrared light rise from the ground. The first one passes a molecule of nitrogen and goes on as strong as before. The second one passes a molecule of oxygen in the same way. The third one meets a molecule of carbon dioxide, which shakes, and only a weak wave goes on.")
def heat(c):
    page(c, FULL, 2.7)
    square(c, (0, 0), (13.46, 0.75), color=None, fill=tint("#92400E", 0.55))
    square(c, (0, 0.75), (13.46, 6.86), color=None, fill=tint("#38BDF8", 0.88))
    c.text((6.73, 0.36), "warm ground", size="small")
    for x, name, symbols, many in ((1.9, "N2", "NN", "78 in 100"), (6.1, "O2", "OO", "21 in 100"), (10.3, "CO2", "OCO", "4 in 10,000")):
        wave(c, (x, 0.95), (x, 2.95), INFRARED, turns=6)
        if name == "CO2":
            wave(c, (x, 4.5), (x, 6.1), INFRARED, height=0.05, turns=6, width=0.8)
        else:
            wave(c, (x, 4.1), (x, 5.9), INFRARED, turns=6)
        spots = pair(c, (x, 3.6), symbols, long=0.72, r=0.27)
        if name == "CO2":
            for p, s in zip(spots, (-1, 1, -1), strict=True):
                c.arrow((p[0], p[1] + s * 0.29), (p[0], p[1] + s * 0.66), color=SHAKE, width=1.6)
        c.label((x + 1.2, 5.5), formula(name), pos="right", gap=0)
        c.text((x + 1.2, 4.95), many, pos="right", gap=0, size="small", color="mutedtext")
