"""S13, Chapter 8, fig:men-problem-another-planet. Twelve invented elements, with a beat of five and one card missing (mass 25 or 26, number 3)."""

from _s13 import page

from chb.figlib import FULL, figure

TABLE = [(4, 1), (7, 2), (10, 3), (13, 2), (15, 1), (19, 1), (22, 2), (29, 2), (31, 1), (35, 1), (38, 2), (41, 3)]
ORDER = [6, 2, 9, 0, 11, 7, 4, 1, 8, 10, 3, 5]
assert sorted(ORDER) == list(range(12))
CARDS = [("ABCDEFGHKLMN"[k], *TABLE[i]) for k, i in enumerate(ORDER)]


@figure("s13-08-problem-another-planet", size=(FULL, 2.3), kind="drawing",
        alt="Twelve cards with a letter, a mass and the number of flox atoms. " + "; ".join(f"{n}: mass {m}, flox {q}" for n, m, q in CARDS) + ".")
def planet(c):
    page(c, FULL, 2.3)
    w, h = 1.95, 2.4
    for k, (n, m, q) in enumerate(CARDS):
        x, y = 0.3 + 2.18 * (k % 6), 3.15 - 2.75 * (k // 6)
        c.rounded_rect(x, y, x + w, y + h, 0.1, color="ink", width=0.9, fill="#F5F3FF")
        c.label((x + w / 2, y + 1.85), rf"\mathrm{{{n}}}", pos="center", size="large")
        c.text((x + w / 2, y + 1.1), f"mass {m}", size="footnotesize")
        for i in range(q):
            c.circle((x + w / 2 + 0.42 * (i - (q - 1) / 2), y + 0.5), 0.17, color="#7C3AED", width=1.0, fill="#DDD6FE")
