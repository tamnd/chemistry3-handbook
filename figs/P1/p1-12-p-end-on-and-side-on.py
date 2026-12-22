"""P1, Chapter 12, fig:mag-p-end-on-and-side-on. Two 2p waves meet head on or side by side: four clouds, simulated."""

from _p1_12 import DOWN, UP, p_dots

from chb.figlib import FULL, figure

LENGTH = 120.752                          # pm, the distance of the nuclei in O2


@figure("p1-12-p-end-on-and-side-on", size=(FULL, 3.55), kind="orbital",
        alt="Four clouds of dots round two nuclei, simulated. Top left, sigma: two p waves meet head on with equal signs, "
            "and a large lobe lies between the nuclei. Top right, sigma star: a free strip parts the two halves. Bottom "
            "left, pi: one lobe above the line of the nuclei and one below it with the other sign. Bottom right, pi star: "
            "four lobes, with free strips along the line and halfway between the nuclei.")
def p_orbitals(c):
    c.fixed = 1.0
    s = 0.0118
    for row, (head_on, words) in enumerate(((True, "head on"), (False, "side by side"))):
        y0 = -4.1 * row
        for x0, sign, name in ((0, 1, r"\sigma" if head_on else r"\pi"),
                               (5.5, -1, r"\sigma^*" if head_on else r"\pi^*")):
            for x, y, w in p_dots(LENGTH, head_on, sign, 1100):
                if abs(x) < 200 and abs(y) < 150:
                    c.circle((x0 + s * x, y0 + s * y), 0.021, n=8, fill=DOWN if w > 0 else UP, color=None)
            for q in (-1, 1):
                c.circle((x0 + q * s * LENGTH / 2, y0), 0.07, fill="ink", color="white", width=0.6)
            c.label((x0 + 2.35, y0 + 0.9), name, size="large")
        c.text((-2.75, y0), words, pos="left", gap=0)
    c.text((0, 1.9), "bonding", pos="above", gap=2)
    c.text((5.5, 1.9), "antibonding", pos="above", gap=2)
