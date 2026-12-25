"""F6, Chapter 7, fig:krl-lab-lists. The names under the letter, the names on the list, and the 20 that are on both."""

from _f6_07 import FULL, GREY, INK, SLIP, SOURCE, figure, page, say, tint


LETTER, LIST, BOTH = 45, 126, 20
assert LETTER - BOTH == 25 and LIST - BOTH == 106


@figure("f6-07-lab-two-lists", size=(FULL, 2.2), aspect="auto", kind="graph",
        alt="Dots in three groups. 25 orange dots: under the letter and not on the list. 20 dots in the middle that are in both. 106 blue dots: "
            "on the list and not under the letter. A frame goes around the 45 of the letter, and another one around the 126 of the list.")
def lab_two_lists(c):
    page(c, FULL, 2.2)
    d, y0 = 0.362, 1.7
    def group(x, n, ink, fill, tall=5):
        for k in range(n):
            c.circle((x + d * (k // tall), y0 + d * (k % tall)), 0.125, n=24, color=ink, fill=fill, width=1.1)
        return x + d * ((n - 1) // tall)
    a = 0.75
    b = group(a, 25, SLIP, tint(SLIP, 0.4))
    m0 = b + 0.95
    m1 = group(m0, 20, INK, tint(INK, 0.35))
    r0 = m1 + 0.95
    r1 = group(r0, 106, SOURCE, tint(SOURCE, 0.4))
    top = y0 + 4 * d
    c.rounded_rect(a - 0.45, y0 - 0.38, m1 + 0.4, top + 0.38, 0.25, color=SLIP, width=1.6)
    c.rounded_rect(m0 - 0.45, y0 - 0.52, min(r1 + 0.4, 13.4), top + 0.52, 0.25, color=SOURCE, width=1.6)
    say(c, a - 0.4, top + 0.95, "the letter, 45 names", pos="right", color=SLIP)
    say(c, r1 + 0.3, top + 0.95, "the list, 126 names", pos="left", color=SOURCE)
    say(c, (a + b) / 2, 0.5, "25", color=SLIP, size="normalsize")
    say(c, (m0 + m1) / 2, 0.5, "20 in both", color=INK, size="normalsize")
    say(c, (r0 + r1) / 2, 0.5, "106", color=SOURCE, size="normalsize")
    assert GREY
