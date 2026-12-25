"""P5, Chapter 7, fig:ram-ruler. The long strip with its two scales and the slider with four marks, drawn at 0.6 of its size."""

from _p5 import GREY, SHAKE, STRUT, page, tint
from _p5_07 import GREEN, place

from chb.figlib import figure

SIZE = 0.6                               # centimetres of the page for one centimetre of the paper
MARKS = {400: 0.0, 425: 2.9, 450: 5.6, 475: 7.9, 500: 10.0, 525: 11.9, 550: 13.6, 575: 15.2, 600: 16.7, 625: 18.0, 650: 19.2}
SLIDER = ((0, "lamp"), (3.1, "O$_2$"), (4.3, "CO"), (4.7, "N$_2$"))


def at(nm):
    """Centimetres from the left end of the strip."""
    return (25000 - place(nm)) / 500


assert all(abs(at(nm) - cm) <= 0.051 for nm, cm in MARKS.items())
assert [round(s / 500, 1) for s in (1556, 2143, 2330)] == [3.1, 4.3, 4.7] and round(at(GREEN), 1) == 12.4


@figure("p5-07-lab-shift-ruler", size=(5.3, 1.65), kind="drawing",
        alt="A long strip of paper with a line. Under the line are wavenumbers from 25,000 on the left to 15,000 on the right, over the line nanometres from 400 to 650. Under the line, with its folded edge against it, lies a small slider with four marks: lamp, O2, CO and N2. The mark of the lamp stands at 532 nanometres. A bar shows five centimetres of the paper.")
def ruler(c):
    page(c, 5.3, 1.65)
    x0 = 0.7
    fx = lambda cm: x0 + SIZE * cm
    y = 2.35
    c.polygon([(0.15, 1.3), (13.3, 1.3), (13.3, 3.35), (0.15, 3.35)], color=GREY, width=0.9, fill="white")
    c.segment((fx(0), y), (fx(20), y), width=1.1)
    for k in range(21):
        if at(GREEN) - 0.8 < k < at(GREEN) + 5.8:
            continue                     # the slider covers these numbers
        c.segment((fx(k), y), (fx(k), y - (0.2 if k % 2 == 0 else 0.12)), width=0.7)
        if k % 4 == 0:
            c.text((fx(k), y - 0.22), STRUT + f"{25000 - 500 * k:,}", pos="below", size="small", gap=0)
    for nm in MARKS:
        c.segment((fx(at(nm)), y), (fx(at(nm)), y + 0.2), color=SHAKE, width=0.9)
        c.text((fx(at(nm)), y + 0.22), STRUT + str(nm), pos="above", size="small", color=SHAKE, gap=0)
    lamp = at(GREEN)
    c.polygon([(fx(lamp - 0.8), y), (fx(lamp + 5.8), y), (fx(lamp + 5.8), 0.75), (fx(lamp - 0.8), 0.75)], color="ink", width=1.0, fill=tint("accent", 0.85))
    for cm, name in SLIDER:
        c.segment((fx(lamp + cm), y), (fx(lamp + cm), y - 0.42), width=2.2 if cm == 0 else 1.2)
        near = {3.1: "left", 4.3: "left", 4.7: "right"}.get(cm)
        c.text((fx(lamp + cm), y - 0.44 if not near else y - 0.55), STRUT + name, pos=near or "below", size="small", gap=0 if not near else 2)
    c.text((fx(lamp + 2.5), 0.65), STRUT + "the slider", pos="below", size="small", gap=0)
    c.text((0.35, 3.65), STRUT + "the long strip", pos="right", size="small", gap=0)
    c.text((4.2, 3.65), STRUT + "nm", pos="right", size="small", color=SHAKE, gap=0)
    c.text((5.0, 3.65), STRUT + "over the line, cm$^{-1}$ under it", pos="right", size="small", gap=0)
    c.arrow((fx(0), 0.75), (fx(5), 0.75), width=0.9, both=True)
    c.text((fx(5) + 0.15, 0.75), STRUT + "5 cm on your paper", pos="right", size="small", gap=0)
