"""T1, Chapter 2, Section 3. The mean molar mass of air as the point where a beam is at rest."""

from _t1 import GREY, MASS, SUGAR, page, tint, words

from chb.figlib import FILL, FULL, figure

H = 2.55
AIR = (("N₂", 0.7808, 28.014, MASS), ("O₂", 0.2095, 31.998, SUGAR), ("Ar", 0.0093, 39.95, GREY), ("CO₂", 0.0004, 44.009, GREY))
MEAN = sum(y * m for _, y, m, _ in AIR)
assert f"{MEAN:.2f}" == "28.97"
X0, X1, A, B = 0.7, 12.8, 26, 46


def at(m):
    return X0 + (X1 - X0) * (m - A) / (B - A)


@figure("t1-02-mean-molar-mass", size=(FULL, H), kind="graph",
        alt="A beam with a scale of the molar mass from 26 to 46 grams per mole. On it stand blocks whose height is the share by moles: a high one of nitrogen at 28, a lower one of oxygen at 32, a flat one of argon at 40, and a line for carbon dioxide at 44. The beam rests on a wedge at 28.97.")
def way(c):
    page(c, FULL, H)
    y = 2.1
    c.path([(X0, y), (X1, y), (X1, y - 0.16), (X0, y - 0.16)], closed=True, width=1.1, fill=tint(GREY, 0.6))
    for m in range(A, B + 1, 2):
        c.segment((at(m), y - 0.16), (at(m), y - 0.32), width=0.8)
        if m not in (28, 30):
            words(c, at(m), y - 0.6, str(m))
    for name, share, m, colour in AIR:
        h = 4.2 * share
        c.path([(at(m) - 0.5, y), (at(m) + 0.5, y), (at(m) + 0.5, y + h), (at(m) - 0.5, y + h)], closed=True, color=colour, width=1.0,
               fill=tint(colour, 0.6), layer=FILL)
        words(c, at(m), y + h + (0.65 if share < 0.7 else 0.35), [name, f"{100 * share:.2f} percent"] if share < 0.7 else [f"{100 * share:.2f} percent"])
        if share > 0.7:
            words(c, at(m), y + h / 2, name)
    x = at(MEAN)
    c.path([(x, y - 0.16), (x - 0.42, y - 1.0), (x + 0.42, y - 1.0)], closed=True, width=1.2, fill="white")
    words(c, x, 0.75, "28.97")
    words(c, 8.4, 0.75, "molar mass in g/mol", colour="mutedtext")
