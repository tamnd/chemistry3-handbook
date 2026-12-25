"""P5, Chapter 5, fig:hcl-lab-crosses. One hundred molecules thrown by a program with the rules of the lab."""

import random

from _p5_05 import FULL, MARKED, STATE0, figure, page, say, says

H = 3.3
SHARE = {0: 2, 1: 5, 2: 7, 3: 7, 4: 6, 5: 4, 6: 3, 7: 1, 8: 1}
FIELDS = [j for j in SHARE for _ in range(SHARE[j])]
PLACES = [("P", j) for j in range(8, 0, -1)] + [None] + [("R", j) for j in range(9)]


def thrown():
    """The same throws as in the check of the text: two dice, one coin, two coins."""
    r, out = random.Random(5), {p: [0, 0] for p in PLACES if p}
    for _ in range(100):
        a, b = r.randint(1, 6), r.randint(1, 6)
        j = FIELDS[6 * (a - 1) + b - 1]
        letter = "R" if j == 0 else r.choice("RP")
        out[letter, j][r.random() < 0.25] += 1
    return out


@figure("p5-05-lab-band-of-crosses", size=(FULL, H), kind="graph",
        alt="Eighteen places from P8 to R8 with a gap in the middle. Over each place stands a pile of filled squares and, on top, open rings, one for each molecule. The highest piles are P2 and P3 with 11 and R2 and R3 with 10. There are 22 rings. Grey steps show the mean: 9.7 at the highest places, 5.6 at R0.")
def draw(c):
    page(c, FULL, H)
    n, x0, y0, w, h = thrown(), 0.75, 1.35, 0.685, 0.44
    assert sum(b for _, b in n.values()) == 22 and [sum(n[p]) for p in (("P", 2), ("P", 3), ("R", 2), ("R", 3))] == [11, 11, 10, 10]
    c.segment((x0 - 0.1, y0), (x0 + 18 * w + 0.1, y0), width=0.9)
    steps = []
    for k, p in enumerate(PLACES):
        x = x0 + (k + 0.5) * w
        mean = 0 if p is None else 100 * SHARE[p[1]] / 36 / (1 if p[1] == 0 else 2)
        steps += [(x - w / 2, y0 + h * mean), (x + w / 2, y0 + h * mean)]
        say(c, x, y0 - 0.3, "−" if p is None else f"{p[0]}{p[1]}", pos="center", size="footnotesize")
        if p:
            light, heavy = n[p]
            for m in range(light + heavy):
                y = y0 + (m + 0.5) * h
                if m < light:
                    c.rounded_rect(x - 0.14, y - 0.14, x + 0.14, y + 0.14, 0.02, color=STATE0, width=0.5, fill=STATE0)
                else:
                    c.circle((x, y), 0.14, color=MARKED, width=1.4)
    c.path(steps, color="muted", width=1.2)
    c.rounded_rect(0.8, 7.36, 1.08, 7.64, 0.02, color=STATE0, width=0.5, fill=STATE0)
    say(c, 1.25, 7.5, "one H³⁵Cl")
    c.circle((0.94, 7.0), 0.14, color=MARKED, width=1.4)
    say(c, 1.25, 7.0, "one H³⁷Cl")
    c.segment((10.0, 7.5), (10.6, 7.5), color="muted", width=1.2)
    say(c, 10.75, 7.5, "the mean")
    says(c, 13.2, 0.4, "computed, with dice from a program")
