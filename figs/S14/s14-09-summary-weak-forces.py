"""S14, Chapter 9, fig:gec-summary. Three things that make the force between molecules strong, each with an example."""

from _s14 import MARK, page
from _s14_09 import celsius, cloud, deg, hold, mol, sign

from chb.figlib import FILL, FULL, figure, models, tint

SPAN = [(deg(celsius(a)), deg(celsius(b))) for a, b in (("helium", "xenon"), ("2,2-dimethylpropane", "pentane"), ("ethene", "formaldehyde"))]


@figure("s14-09-summary-weak-forces", size=(FULL, 2.9), kind="drawing",
        alt="Three boxes with arrows to one box, the force between molecules. More electrons: from helium at -269 °C to xenon at -108 °C. More contact: from the round pentane at "
            "10 °C to the long one at 36 °C. Two ends that stay: from C2H4 at -104 °C to CH2O at -19 °C.")
def summary(c):
    page(c, FULL, 2.9)
    c.rounded_rect(2.7, 0.25, 10.8, 1.1, 0.15, color=MARK, width=1.6, fill=tint(MARK, 0.9))
    c.text((6.75, 0.68), "a stronger force, a higher boiling point", color=MARK)
    for k, (head, low, high) in enumerate((("more electrons", "He", "Xe"), ("more to touch", "round", "long"), ("two ends that stay", "C$_2$H$_4$", "CH$_2$O"))):
        x = 2.25 + 4.48 * k
        c.rounded_rect(x - 2.1, 2.55, x + 2.1, 7.15, 0.15, color="muted", width=0.9)
        c.text((x, 6.75), head)
        c.arrow((x, 2.5), (x + (0.9 - 0.9 * k), 1.18), color=MARK, width=2.0)
        c.text((x - 0.25, 3.45), rf"\strut {low}: {SPAN[k][0]}", pos="center", size="small")
        c.text((x - 0.25, 2.97), rf"\strut {high}: {SPAN[k][1]}", pos="center", size="small")
    cloud(c, (1.15, 5.1), r=0.4, signs=False)
    cloud(c, (2.95, 5.1), r=1.0, signs=False)
    for name, x, y, turn, tilt in (("2-2-dimethylpropane", 5.3, 5.1, 25, 15), ("pentane", 7.35, 5.55, 0, 8), ("pentane", 7.35, 4.6, 0, 8)):
        models.molecule(c, mol(name), turn=turn, tilt=tilt, scale=0.34, at=(x, y))
    for x in (10.25, 12.15):
        c.rounded_rect(x - 0.8, 4.75, x + 0.8, 5.45, 0.35, width=0.9, fill=tint("#6B7280", 0.85), layer=FILL)
        sign(c, (x - 0.45, 5.1), "-")
        sign(c, (x + 0.45, 5.1), "+")
    hold(c, (11.12, 5.1), (11.28, 5.1), step=0.1)
