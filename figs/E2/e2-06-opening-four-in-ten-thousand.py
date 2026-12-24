"""E2, Chapter 6: ten thousand molecules of dry air, and four of them are carbon dioxide."""

from _e2_06 import FULL, STUFF, figure, np, page, words

H = 3.4
ACROSS, DOWN = 125, 80                    # ten thousand places, one for each molecule


@figure("e2-06-opening-four-in-ten-thousand", size=(FULL, H), kind="particles",
        alt="A field of ten thousand small grey dots. Four red dots, drawn larger, are scattered far apart in it. A line under the field says: 10,000 molecules of dry air, and 4 of them are CO2.")
def draw(c):
    page(c, FULL, H)
    rng = np.random.default_rng(1958)
    x, y = (a.ravel().astype(float) for a in np.meshgrid(np.arange(ACROSS), np.arange(DOWN)))
    inside = np.flatnonzero((x > 9) & (x < ACROSS - 10) & (y > 9) & (y < DOWN - 10))
    x, y = 0.18 + 0.1057 * (x + rng.uniform(-0.38, 0.38, x.size)), 0.72 + 0.0985 * (y + rng.uniform(-0.38, 0.38, y.size))
    four = {int(k) for k in rng.choice(inside, 4, replace=False)}
    for row in range(DOWN):               # one path for each row of dots
        dots = " ".join(f"({x[k]:.3f},{y[k]:.3f}) -- +(.001,0)" for k in range(row * ACROSS, (row + 1) * ACROSS) if k not in four)
        c.raw(rf"\draw[draw={{rgb,255:red,122;green,136;blue,156}},line width=1.2pt,line cap=round] {dots};")
    for k in four:
        c.circle((x[k], y[k]), 0.13, color="white", fill="white", width=1.0)
        c.point((x[k], y[k]), color=STUFF, r=3.2)
    words(c, 6.73, 0.25, "10,000 molecules of dry air, and 4 of them are CO₂")
