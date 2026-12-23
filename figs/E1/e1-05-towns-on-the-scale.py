"""E1, Chapter 5, fig:tea-towns. Three invented towns on the scale of hardness of the Drinking Water Inspectorate."""

from _e1_05 import CALCIUM, HARD, TEA, lines, mug, page, quad, say, skin, tint

from chb.figlib import FULL, figure

CLASSES = ((0, 100, "soft"), (100, 150, "moderately soft"), (150, 200, "slightly hard"), (200, 300, "moderately hard"), (300, 400, "hard"))
TOWNS = (("town A", 30, TEA, 0), ("town B", 175, "#A9521B", 5), ("town C", 330, HARD, 3))


@figure("e1-05-towns-on-the-scale", size=(FULL, 2.6), kind="drawing",
        alt="A bar from 0 to 400 milligrams per litre in five classes from soft to hard. Town A at 30 has a clear cup without a skin, town B at 175 a thin skin, and town C at 330 "
            "a darker cup with a thick skin.")
def towns(c):
    page(c, FULL, 2.6)
    x0, k = 0.5, 0.0305
    for i, (a, b, words) in enumerate(CLASSES):
        quad(c, x0 + k * a, 1.4, x0 + k * b, 2.0, fill=tint(CALCIUM, 0.93 - 0.16 * i), colour="ink", width=0.7)
        p = words.split()
        lines(c, x0 + k * (a + b) / 2, 0.75, p, step=0.38)
    for t in (0, 100, 150, 200, 300):
        c.text((x0 + k * t, 1.15), f"{t}", size="footnotesize")
    for name, h, colour, plates in TOWNS:
        x = x0 + k * h + (0.2 if h == 30 else 0)
        c.arrow((x0 + k * h, 2.75), (x0 + k * h, 2.05), color=CALCIUM, width=1.3)
        s = mug(c, x, 3.0, 1.7, 1.6, 0.78, colour)
        if plates:
            skin(c, x - 0.78, x + 0.78, s, plates, seed=2, width=1.6 if plates > 4 else 3.4)
        say(c, x, 5.35, name)
        say(c, x, 4.95, f"{h} mg/L", "mutedtext")
