"""F3, Chapter 12, fig:awt-share-on-a-ruler. The share of the heavy silver as a part of the way between the two masses."""

from _f3_12 import HEAVY, LIGHT, MEAN, SILVER, WEIGHT

from chb.figlib import FULL, figure

LOW, HIGH = round(SILVER[0][0], 5), round(SILVER[1][0], 5)
MEAN_U = float(WEIGHT["Ag"]["value"])
PART = (MEAN_U - LOW) / (HIGH - LOW)
assert (f"{PART:.4f}", f"{MEAN_U - LOW:.3f}", f"{HIGH - LOW:.3f}", f"{(LOW + HIGH) / 2:.3f}") == ("0.4816", "0.963", "2.000", "107.905")


@figure("f3-12-share-on-a-ruler", size=(FULL, 1.55), aspect="auto", kind="drawing",
        alt="A line from the light silver, 106.905 u, to the heavy silver, 108.905 u. The whole way is 2.000 u long. The atomic "
            "weight, 107.868 u, stands a little to the left of the middle. The way to it is 0.963 u long, and this is 48.16 "
            "percent of the whole way.")
def share_on_a_ruler(c):
    c.view(0, 381.6, 14.4, 126)
    a, b, y = 40, 341.6, 62
    m, half = a + PART * (b - a), (a + b) / 2
    c.segment((a, y), (b, y), width=1.0)
    c.segment((a, y), (m, y), color=MEAN, width=3.2)
    for k in range(11):
        x = a + k * (b - a) / 10
        c.segment((x, y - (6 if k == 5 else 3)), (x, y), width=0.6)
    c.text((half + 3, y - 14), "middle", pos="right", gap=0, color="muted")
    for x, colour in ((a, LIGHT), (b, HEAVY), (m, MEAN)):
        c.point((x, y), color=colour, r=3.6)
    c.text((a, y - 18), f"{LOW:.3f} u", gap=0, color=LIGHT)
    c.text((a, y - 30), "light silver", gap=0, color=LIGHT)
    c.text((b, y - 18), f"{HIGH:.3f} u", gap=0, color=HEAVY)
    c.text((b, y - 30), "heavy silver", gap=0, color=HEAVY)
    c.segment((m, y - 5), (m, y - 25), color=MEAN, width=0.6)
    c.text((m, y - 33), f"atomic weight, {MEAN_U:.3f} u", gap=0, color=MEAN)
    for x1, up, words, colour in ((m, 18, f"{MEAN_U - LOW:.3f} u, that is {100 * PART:.2f} \\% of the way", MEAN), (b, 42, f"the whole way, {HIGH - LOW:.3f} u", "ink")):
        c.segment((a, y + 6), (a, y + up + 4), color="muted", width=0.5)
        c.segment((x1, y + 6), (x1, y + up + 4), color="muted", width=0.5)
        c.arrow((a, y + up), (x1, y + up), color=colour, width=0.9, both=True)
        c.text(((a + x1) / 2, y + up + 9), words, gap=0, color=colour)
