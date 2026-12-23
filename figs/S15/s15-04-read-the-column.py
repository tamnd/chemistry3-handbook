"""S15, Chapter 4, fig:kar-read-the-column. The share of carbon in eight compounds, as bars. The still picture of interactive/read-the-column."""

from _s15 import MARK, STRUT, page
from _s15_04 import SHARE, num

from chb.figlib import FULL, figure, tint

ROWS = (("carbon monoxide", 1), ("carbon dioxide", 1), ("ethylene", 2), ("propylene", 3), ("acetic acid", 2), ("acetic anhydride", 4), ("ethanol", 2), ("diethyl ether", 4))
assert all(SHARE[g]["C"] == 12 * n for g, n in ROWS)
SAID = {"ethanol": "alcohol", "diethyl ether": "ether"}


@figure("s15-04-read-the-column", size=(FULL, 2.75), kind="graph",
        alt="Eight bars that start at 0, each cut into pieces of 12. The share of carbon is 12 in carbon monoxide and in carbon dioxide, 24 in ethylene, 36 in propylene, 24 in acetic acid, 48 in acetic anhydride, 24 in alcohol and 48 in ether. Lines stand at 12, 24, 36 and 48.")
def column(c):
    page(c, FULL, 2.75)
    x0, k, high = 3.4, 0.17, 0.66
    for t in (0, 12, 24, 36, 48):
        c.segment((x0 + k * t, 1.05), (x0 + k * t, 6.75), color="muted", width=0.5)
        c.text((x0 + k * t, 0.75), str(t))
    c.text((x0 + k * 24, 0.25), "carbon in one molecule, when half a molecule of hydrogen is 1")
    for i, (g, n) in enumerate(ROWS):
        y = 6.35 - high * i
        for p in range(n):
            c.rounded_rect(x0 + 12 * k * p, y - 0.2, x0 + 12 * k * (p + 1), y + 0.2, 0.02, width=0.8, color=MARK, fill=tint(MARK, 0.55))
        c.text((x0 - 0.15, y), STRUT + SAID.get(g, g), pos="left")
        c.text((x0 + k * 48 + 0.75, y), STRUT + num(SHARE[g]["C"]))
