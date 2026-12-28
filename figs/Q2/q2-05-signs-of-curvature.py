"""Q2, Chapter 5, fig:sad-signs. Two curvatures at four places, and the kind of each place."""
from _q2_05 import BAD, FULL, GOOD, HIGH, LOW, STRUT, VALLEYS, figure, np, num, page, split


@figure("q2-05-signs-of-curvature", size=(FULL, 1.9), aspect="auto", kind="drawing",
        alt="A table with four places. Left valley: curvatures 410.5 and 4068.2, none below zero, a valley. High pass: −750.9 and 490.2, one below zero, a pass. Low pass: −735.2 and 510.9, one below zero, a pass. An invented peak: −300 and −100, two below zero, a peak. Small curves show the bend, green up and red down.")
def chart(c):
    page(c, FULL, 1.9)
    data = [("left valley", *split(*VALLEYS["left"])[0], "valley"), ("high pass", *split(*HIGH)[0], "pass"),
            ("low pass", *split(*LOW)[0], "pass"), ("a peak, invented", -300.0, -100.0, "peak")]
    assert [num(d[1], 1) for d in data[:3]] == ["410.5", "−750.9", "−735.2"]
    y = 4.35
    for x, w, pos in ((0.3, "place", "right"), (5.7, "first curvature", "left"), (8.6, "second curvature", "left"), (10.6, "below zero", "center"), (12.6, "kind", "center")):
        c.text((x, y), STRUT + w, pos=pos, gap=0, color="muted")
    c.segment((0.2, y - 0.4), (13.4, y - 0.4), color="muted", width=0.7)
    for i, (name, a, b, kind) in enumerate(data):
        y = 3.4 - 0.85 * i
        c.text((0.3, y), STRUT + name, pos="right", gap=0)
        for x, v in ((5.7, a), (8.6, b)):
            color = GOOD if v > 0 else BAD
            c.text((x, y), STRUT + num(v, 1), pos="left", gap=0, color=color)
            u = np.linspace(-1, 1, 25)
            s = 1 if v > 0 else -1
            c.path([(x - 1.75 + 0.3 * t, y - 0.13 * s + 0.28 * s * t * t) for t in u], color=color, width=1.8)
        n = int(a < 0) + int(b < 0)
        c.text((10.6, y), STRUT + ("none", "one", "two")[n], gap=0)
        c.text((12.6, y), STRUT + kind, gap=0)
        if i < 3:
            c.segment((0.2, y - 0.42), (13.4, y - 0.42), color="light", width=0.6)
