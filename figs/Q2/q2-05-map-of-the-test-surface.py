"""Q2, Chapter 5, fig:sad-map. The test surface with its valleys and passes, and the main directions at the passes."""
from _q2_05 import BAD, FULL, GOOD, HIGH, LOW, STRUT, VALLEYS, VALLEY_COLOR, figure, height, land, lines, np, num, page, split


@figure("q2-05-map-of-the-test-surface", size=(FULL, 3.6), kind="graph",
        alt="A map with lines of equal height. Three valleys: left −146.7, middle −80.8, right −108.2. Between them two passes, the high one −40.7 and the low one −72.2. At each pass a solid red line lies along the direction in which the ground falls, and a dashed green one across it.")
def chart(c):
    page(c, FULL, 3.6)
    f = land(c, (-1.6, 1.2), (-0.35, 1.95), (1.2, 1.0, 10.33, 8.5), xticks=(-1.5, -1, -0.5, 0, 0.5, 1), yticks=(0, 0.5, 1, 1.5), aside=0.75)
    for top in (HIGH, LOW):
        b, soft, stiff = split(*top)
        assert b[0] < 0 < b[1]
        for d, color, dash in ((soft, BAD, "solid"), (stiff, GOOD, "dashed")):
            c.path([f(*(np.array(top) + s * 0.17 * d)) for s in (-1, 1)], color=color, width=2.2, dash=dash)
        c.point(f(*top), color="ink", r=2.8)
    c.text(f(*HIGH) + (-0.55, -0.72), STRUT + "high pass, " + num(height(*HIGH), 1), pos="center", gap=0, halo=True)
    c.text(f(*LOW) + (0.62, 0.42), STRUT + "low pass, " + num(height(*LOW), 1), pos="right", gap=0, halo=True)
    for (name, p), d in zip(VALLEYS.items(), ((0.0, 0.42), (-0.35, 0.36), (0.15, -0.42)), strict=True):
        c.point(f(*p), color=VALLEY_COLOR[name], r=2.8)
        c.text(f(*p) + d, STRUT + f"{name}, {num(height(*p), 1)}", gap=0, color=VALLEY_COLOR[name], halo=True)
    lines(c, 10.65, 7.6, "At a pass", "the ground", pos="right")
    for y, color, dash, w in ((6.35, BAD, "solid", "falls"), (5.75, GOOD, "dashed", "rises")):
        c.segment((10.65, y), (11.45, y), color=color, width=2.2, dash=dash)
        c.text((11.6, y), STRUT + w, pos="right", gap=0)
    lines(c, 10.65, 4.7, "The heights", "have no unit.", pos="right", color="muted")
