"""F7, Chapter 9, fig:see-overtone. The stretch and the double step of the bend of carbon dioxide, before and after they mix."""

from _f7 import page
from _f7_09 import RAMAN, SHAKE, places, seen

from chb.figlib import FULL, figure


@figure("f7-09-overtone-meets-a-stretch", size=(FULL, 2.9), kind="graph",
        alt="Levels of carbon dioxide. On the left the stretch by itself at 1333, on the right the double step of the bend by itself at 1334, nearly the same height. In the middle the two levels after mixing, at 1388.15 and at 1285.40, with a gap of 102.75. Broken lines join each of the two outer levels with both levels in the middle.")
def levels(c):
    page(c, FULL, 2.9)
    low, high = seen("CO2")[1]
    alone = {r: v for v, r in places("CO2")}
    stretch, bend = alone["Sg"], alone["Pu"]
    assert (stretch, 2 * bend) == (1333, 1334) and abs(high - low - 102.75) < 1e-6 and abs((high + low) / 2 - 1336.775) < 1e-6

    def y(v):
        return 1.35 + (v - low) * 0.0355
    for x, v, words, more in ((2.3, stretch, "stretch", "one step"), (11.2, 2 * bend, "bend", "two steps")):
        c.segment((x - 1.1, y(v)), (x + 1.1, y(v)), width=2.6)
        c.text((x, y(v) + 0.32), str(int(v)))
        c.text((x, y(v) - 0.35), words, size="small")
        c.text((x, y(v) - 0.8), more, size="small", color="mutedtext")
        inner = x + (1.1 if x < 6 else -1.1)
        for w in (low, high):
            c.segment((inner, y(v)), (5.4 if x < 6 else 8.0, y(w)), color="muted", width=0.9, dash="dashed")
    for w in (low, high):
        c.segment((5.4, y(w)), (8.0, y(w)), color=RAMAN, width=3.0)
    c.text((6.7, y(high) + 0.32), f"{high:.2f}", color=RAMAN)
    c.text((6.7, y(low) - 0.35), f"{low:.2f}", color=RAMAN)
    for s, w in ((1, high), (-1, low)):
        c.arrow((6.7, y((low + high) / 2) + s * 0.35), (6.7, y(w) - s * 0.08), color=SHAKE, width=1.4)
    c.text((6.7, y((low + high) / 2)), f"{high - low:.2f}", size="small")
    c.text((2.3, 6.9), "by itself", size="small", color="mutedtext")
    c.text((11.2, 6.9), "by itself", size="small", color="mutedtext")
    c.text((6.7, 6.9), "mixed, as measured", size="small", color="mutedtext")
