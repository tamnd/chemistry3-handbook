"""P1, Chapter 2, fig:mol-problem-which-mole. Three things with one mole, and one with a tenth of a mole."""

from _p1_02 import MARK, MOLE, VM, tint

from chb.figlib import FULL, figure

COLOURS = "real"   # dark mode of the site keeps them

assert f"{18.0 / MOLE['water']:.2f}" == "1.00" and f"{342 / MOLE['sugar']:.2f}" == "1.00"
assert f"{24.8 / VM:.2f}" == "1.00" and f"{5.6 / MOLE['iron']:.2f}" == "0.10"


@figure("p1-02-problem-which-mole", size=(FULL, 1.75), kind="drawing",
        alt="Four things in a row. A: a block of ice, 18.0 g. B: a balloon with 24.8 L of helium at 25 degrees and 1 bar. "
            "C: an iron nail, 5.6 g. D: a bag of sugar, 342 g. The drawings are not to one scale.")
def which_mole(c):
    for k, (name, words) in enumerate((("A", "ice, 18.0 g"), ("B", "helium, 24.8 L"), ("C", "iron, 5.6 g"),
                                       ("D", "sugar, 342 g"))):
        x = 5.2 * k
        c.text((x - 1.9, 4.6), name, pos="center", gap=0, color=MARK)
        c.text((x, -0.75), words, pos="center", gap=0)
    s, t, x, y = 2.0, 0.7, -1.35, 0.3
    for pts in ([(x, y), (x + s, y), (x + s, y + s), (x, y + s)], [(x, y + s), (x + s, y + s), (x + s + t, y + s + t), (x + t, y + s + t)],
                [(x + s, y), (x + s + t, y + t), (x + s + t, y + s + t), (x + s, y + s)]):
        c.polygon(pts, fill=tint("accent", 0.82), width=0.9)
    x = 5.2
    c.path([(x, 1.2), (x + 0.12, 0.8), (x - 0.1, 0.5), (x + 0.05, 0.15)], width=0.8)
    c.circle((x, 2.95), 1.6, width=1.0, fill=tint(MARK, 0.7))
    c.polygon([(x - 0.18, 1.12), (x + 0.18, 1.12), (x, 1.38)], width=0.9, fill=tint(MARK, 0.7))
    x = 10.4
    grey = tint("ink", 0.6)
    c.polygon([(x - 0.16, 0.95), (x + 0.16, 0.95), (x + 0.16, 3.7), (x - 0.16, 3.7)], width=0.8, fill=grey)
    c.polygon([(x - 0.16, 0.95), (x + 0.16, 0.95), (x, 0.3)], width=0.8, fill=grey)
    c.rounded_rect(x - 0.6, 3.7, x + 0.6, 3.95, 0.06, width=0.8, fill=grey)
    x = 15.6
    c.path([(x - 1.2, 0.3), (x + 1.2, 0.3), (x + 1.25, 3.5), (x + 0.9, 3.9), (x - 0.9, 3.9), (x - 1.25, 3.5)], closed=True, width=1.0,
           fill="white")
    c.segment((x - 1.25, 3.5), (x + 1.25, 3.5), width=0.7)
    c.rounded_rect(x - 0.95, 1.2, x + 0.95, 2.4, 0.1, width=0.6, fill=tint("ink", 0.92))
    c.text((x, 1.8), "sugar", pos="center", gap=0)
