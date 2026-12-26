"""P5, Chapter 7, fig:ram-two-spectra. Carbon dioxide in infrared light above, and in Raman light below."""

from _p5 import SHAKE, STRUT, page
from _p5_07 import Axis

from chb.figlib import figure

INFRARED, RAMAN = ((667.4, "667"), (2349.1, "2349")), ((1285.4, "1285"), (1388.2, "1388"))


@figure("p5-07-one-substance-two-spectra", size=(5.3, 2.7), kind="spectrum",
        alt="One scale from 2600 on the left to 400 on the right. Two lines go up from it, 2349 and 667, with the words infrared light. Two dashed lines go down from it, 1388 and 1285, with the words Raman light. No line up has a partner down.")
def two(c):
    page(c, 5.3, 2.7)
    a = Axis(c, 0.7, 12.9, 2600, 400, 3.5)
    c.segment((0.7, 3.5), (12.9, 3.5), width=0.9)
    for p, name in INFRARED:
        c.segment((a(p), 3.5), (a(p), 5.5), width=2.2)
        c.text((a(p), 5.52), STRUT + name, pos="above", size="small", gap=0)
    for p, name in RAMAN:
        c.segment((a(p), 3.5), (a(p), 1.5), color=SHAKE, width=2.2, dash="dashed")
        c.text((a(p) + (0.2 if p < 1300 else -0.2), 1.48), STRUT + name, pos="below", size="small", color=SHAKE, gap=0)
    c.text((a(1650), 4.9), STRUT + "infrared light")
    c.text((a(1900), 2.1), STRUT + "Raman light", color=SHAKE)
    for x, y, words in ((2349, 4.5, ("against", "each other")), (667, 4.5, ("the bend",))):
        for k, w in enumerate(words):
            c.text((a(x) + 0.15, y - 0.4 * k), STRUT + w, pos="right", size="small", color="mutedtext", gap=0)
    c.text((a(1285) + 0.15, 2.1), STRUT + "in step, twice because of", pos="right", size="small", color="mutedtext", gap=0)
    c.text((a(1285) + 0.15, 1.7), STRUT + "the bend beside it", pos="right", size="small", color="mutedtext", gap=0)
    for t in (2500, 2000, 1500, 1000, 500):
        c.segment((a(t), 3.44), (a(t), 3.56), width=0.8)
        c.segment((a(t), 0.62), (a(t), 0.72), width=0.8)
        c.text((a(t), 0.6), STRUT + str(t), pos="below", size="small", gap=0)
    c.segment((0.7, 0.72), (12.9, 0.72), width=0.8)
    c.text((13.35, 0.95), STRUT + "cm$^{-1}$", pos="left", size="small", gap=0)
