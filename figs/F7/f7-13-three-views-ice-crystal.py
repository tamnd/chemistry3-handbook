"""F7, Chapter 13, fig:wlp-three-views. A snow crystal in the photograph 814 of Wilson Bentley, the oxygen atoms of ice along the axis, and the name of all moves."""

from _f7_13 import GLIDE, MIRROR, TURN, ice, page

from chb.figlib import FULL, figure, photo


@figure("f7-13-three-views-ice-crystal", size=(FULL, 2.5), kind="three-views",
        alt="Three views of ice. What you see: a photograph of a snow crystal with six short arms. What the particles do: oxygen atoms in a net of six-sided rings, seen along the axis, with the box of one cell. What the symbols say: P 6 3 over m m c.")
def f(c):
    page(c, FULL, 2.5)
    for x, words in ((2.2, "what you see"), (6.8, "what the particles do"), (11.4, "what the symbols say")):
        c.text((x, 5.95), words)
    p = photo.read("photos/snow-star-814")
    w = min(4.0, 5.0 * p.width / p.height)
    photo.show(c, p, width=w, at=(2.2 - w / 2, 5.45), bar=False, credit=False)
    box = (4.75, 0.45, 8.85, 5.45)
    at = [(x, y, z) for x, y, z in ice(3) if box[0] + 0.15 < 6.8 + 0.36 * x < box[2] - 0.15 and box[1] + 0.15 < 2.6 + 0.36 * y < box[3] - 0.15]
    for a in at:
        for b in at:
            if a < b and 0.1 < ((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2) ** 0.5 < 2.7:
                c.segment((6.8 + 0.36 * a[0], 2.6 + 0.36 * a[1]), (6.8 + 0.36 * b[0], 2.6 + 0.36 * b[1]), color="light", width=2.0)
    for x, y, _ in at:
        c.circle((6.8 + 0.36 * x, 2.6 + 0.36 * y), 0.15, color="ink", fill="#F87171", width=0.6)
    a = 0.36 * 4.506
    c.path([(6.8, 2.6), (6.8 + a, 2.6), (6.8 + a / 2, 2.6 + 0.8660254 * a), (6.8 - a / 2, 2.6 + 0.8660254 * a)], closed=True, color="ink", width=1.3, dash="dashed")
    c.label((11.4, 3.7), r"P\,6_3/m\,m\,c", pos="center", size="large")
    for y, words, color in ((2.75, "a turn that climbs", TURN), (2.1, "a mirror", MIRROR), (1.45, "a glide", GLIDE)):
        c.text((11.4, y), words, size="small", color=color)
