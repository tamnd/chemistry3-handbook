"""T1, Chapter 10, Section 2. The salt every fifteen minutes. The same share leaves in each step."""

from _t1_10 import FULL, SALT, figure, math, page, plot, rect, tint, words

H = 3.1
SALTS = [2000 * math.exp(-15 * k / 20) for k in range(7)]
assert [round(v) for v in SALTS[:4]] == [2000, 945, 446, 211] and round(100 * (1 - math.exp(-0.75))) == 53


@figure("t1-10-equal-shares", size=(FULL, H), kind="graph",
        alt="Six columns for the salt in the tank at 0, 15, 30, 45, 60 and 75 minutes: 2000, 945, 446, 211, 100 and 47 grams. The lower dark part of each column is as high as the next column. It is what stays, 47 percent. The light upper part leaves in the next fifteen minutes, 53 percent.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.6, 1.1, 10.2, 6.7), (-7.5, 82.5), (0, 2100), (0, 15, 30, 45, 60, 75), (0, 500, 1000, 1500, 2000), "Time, min", "Salt in the tank, g")
    for k in range(6):
        a, b = at(15 * k - 4.2, 0), at(15 * k + 4.2, 0)
        rect(c, a[0], a[1], b[0], at(0, SALTS[k])[1], colour=None, fill=tint(SALT, 0.75))
        rect(c, a[0], a[1], b[0], at(0, SALTS[k + 1])[1], colour=None, fill=tint(SALT, 0.15))
        rect(c, a[0], a[1], b[0], at(0, SALTS[k])[1], width=0.9)
        words(c, at(15 * k, 0)[0], at(0, SALTS[k])[1] + 0.25, f"{SALTS[k]:.0f}")
        if k < 3:
            c.segment((b[0], at(0, SALTS[k + 1])[1]), (at(15 * k + 10.8, 0)[0], at(0, SALTS[k + 1])[1]), color="muted", width=0.7, dash="dashed")
    x = at(6, 0)[0]
    words(c, x, at(0, 1550)[1], r"53 \% leaves in the next 15 minutes", pos="right", colour=SALT)
    words(c, at(36, 0)[0], at(0, 700)[1], r"the dark part stays: 47 \%", pos="right", colour=SALT)
