"""F3, Chapter 12, fig:awt-ratio-against-a-standard. Two waters go through one machine that shows too much. The factor of the
machine stands in both readings and leaves the quotient. The readings are made up; the ratios are those of the juice and of
the standard water in refs/possolo2015.yaml."""

from _f3_12 import DELTA, HEAVY, JUICE, MEAN, R_STANDARD, WATER, tint, tumbler

from chb.figlib import FULL, figure

COLOURS = "real"
TRUE = (1e6 * R_STANDARD * (1 + DELTA["juice"] / 1000), 1e6 * R_STANDARD)
SHOWN = (172.20, 169.45)
assert [f"{v:.2f}" for v in TRUE] == ["158.28", "155.76"]
assert f"{TRUE[0] / TRUE[1]:.4f}" == f"{SHOWN[0] / SHOWN[1]:.4f}" == "1.0162"
assert all(abs(s / t - 1.088) < 0.0005 for s, t in zip(SHOWN, TRUE, strict=True))


@figure("f3-12-ratio-against-a-standard", size=(FULL, 2.5), kind="drawing",
        alt="Two rows. A glass of juice with the ratio 158.28 and a glass of standard water with 155.76 go into the same box, a "
            "machine that shows 1.088 times too much. The readings are 172.20 and 169.45. On the right the two quotients, of "
            "the readings and of the true ratios, are both 1.0162.")
def ratio_against_a_standard(c):
    rows = (3.1, 0.5)
    c.path([(4.95, 0.1), (8.1, 0.1), (8.1, 4.9), (4.95, 4.9)], closed=True, fill=tint(MEAN, 0.88), color=MEAN, width=1.0)
    c.text((6.52, 2.85), "the machine", color=MEAN)
    c.text((6.52, 2.3), "shows 1.088 times", color=MEAN)
    c.text((6.52, 1.8), "the true ratio", color=MEAN)
    for y, colour, name, true, shown in zip(rows, (JUICE, WATER), ("juice", "standard"), TRUE, SHOWN, strict=True):
        tumbler(c, 0.8, y, 1.2, 1.5, colour)
        c.text((0.8, y - 0.35), name)
        c.text((3.3, y + 1.15), f"{true:.2f}")
        c.arrow((2.0, y + 0.7), (4.8, y + 0.7), width=1.0)
        c.arrow((8.25, y + 0.7), (9.0, y + 0.7), width=1.0)
        c.text((9.95, y + 0.7), f"{shown:.2f}", color=HEAVY)
    c.text((3.3, 5.35), "true ratio, in a million")
    c.text((9.95, 5.35), "reading", color=HEAVY)
    for x, y, a, b, colour in ((13.6, 3.55, "172.20", "169.45", HEAVY), (13.6, 1.25, "158.28", "155.76", "ink")):
        c.text((x - 0.9, y + 0.42), a, color=colour)
        c.text((x - 0.9, y - 0.42), b, color=colour)
        c.segment((x - 1.65, y), (x - 0.15, y), color=colour, width=0.8)
        c.text((x + 0.1, y), "= 1.0162", pos="right", gap=0, color=colour)
    c.arrow((10.75, 3.75), (11.75, 3.6), color="muted", width=0.8)
    c.arrow((10.75, 1.4), (11.75, 3.1), color="muted", width=0.8)
