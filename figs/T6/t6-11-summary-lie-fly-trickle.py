"""T6, Chapter 11, summary. Three beds on one line."""

# names
import math

from _t6 import FILL, LINE, page, says, tint, words
from _t6_09 import CLAY
from _t6_11 import FIRE, GAS, LIQUID, grain, packed

from chb.figlib import FULL, figure
# end

H = 2.6


@figure("t6-11-summary-lie-fly-trickle", size=(FULL, H), kind="drawing",
        alt="Three vessels. Grains lie: each gap mixes a little, the price is pressure and a hill of heat. Grains fly: one temperature and fresh grains, the price is gas in bubbles and wear. Liquid trickles: three phases meet on a grain, the price is dry places.")
def way(c):
    page(c, FULL, H)
    y0, y1 = 2.55, 5.4
    texts = (("They lie.", ["Good: like a tube.", "Price: pressure,", "a hill of heat."]), ("They fly.", ["Good: one temperature.", "Price: bubbles, wear."]), ("Liquid trickles.", ["Good: gas and liquid", "meet on a grain.", "Price: dry places."]))
    for i, (head, t) in enumerate(texts):
        x = 2.3 + 4.55 * i
        words(c, x, 6.2, head, colour=FIRE)
        c.path([(x - 1.2, y1 + 0.35), (x - 1.2, y0), (x + 1.2, y0), (x + 1.2, y1 + 0.35)], color=LINE, width=1.8)
        words(c, x, 1.65, t)
        if i == 0:
            for u, v in packed(x - 1.17, y0 + 0.03, x + 1.17, y1, 0.2):
                hot = abs(v - 4.55) < 0.45
                grain(c, u, v, 0.2, colour="#B91C1C" if hot else CLAY)
        elif i == 1:
            holes = ((x - 0.5, 3.2, 0.25), (x + 0.45, 4.2, 0.4))
            for u, v in packed(x - 1.15, y0 + 0.05, x + 1.15, y1 + 0.1, 0.13, shake=0.7):
                if all(math.dist((u, v), h[:2]) > h[2] + 0.1 for h in holes):
                    grain(c, u, v, 0.09)
            for u, v, r in holes:
                c.circle((u, v), r, color=GAS, width=1.4, fill="#ffffff")
        else:
            for j, (u, v) in enumerate(packed(x - 1.17, y0 + 0.05, x + 1.17, y1, 0.26)):
                if (j * 5) % 7:
                    c.circle((u, v), 0.26, fill=tint(LIQUID, 0.5), color=LIQUID, width=0.7, layer=FILL)
                grain(c, u, v, 0.2, share=0.5 if (j * 5) % 7 else 0.75)
    says(c, 13.35, 0.3, "drawn, not to scale")
