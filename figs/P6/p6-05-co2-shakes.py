"""P6, Chapter 5, fig:stp-co2-shakes. The still picture of the moving figure: five moments of one swing for three motions."""

from _p6_05 import BEND, ENERGY, FAST, FULL, GREY, MANY, SLOW, SMALL, WAY, elements, page, pi, sin, words

from chb.figlib import figure


@figure("p6-05-co2-shakes", size=(FULL, 2.9), kind="drawing",
        alt="Three rows of five pictures of a molecule O, C, O: at rest, at one end of the swing, at rest, at the other end, at "
            "rest. In the bend the oxygens go up while the carbon goes down. In the slow stretch both oxygens go out and in. In "
            "the fast stretch the carbon goes to one oxygen and then to the other.")
def f(c):
    page(c, FULL, 2.9)
    for i, s in enumerate(("middle", "one end", "middle", "other end", "middle")):
        words(c, 3.75 + 2.15 * i, 6.95, s, size=SMALL, color=GREY)
    for y, name, th, color in ((5.6, "bend", BEND, WAY), (3.55, "slow stretch", SLOW, MANY), (1.5, "fast stretch", FAST, ENERGY)):
        words(c, 1.25, y + 0.2, name, color=color)
        words(c, 1.25, y - 0.25, f"{th:.0f} K", size=SMALL, color=GREY)
        for i in range(5):
            x, a = 3.75 + 2.15 * i, sin(pi * i / 2)
            m, up = 12.011 / 31.998, name == "bend"          # the middle of the masses stays where it is
            if up:
                p = [(-0.62, 0.36 * a * m * 2), (0, -0.36 * a * 1.2), (0.62, 0.36 * a * m * 2)]
            elif name == "slow stretch":
                p = [(-0.62 - 0.17 * a, 0), (0, 0), (0.62 + 0.17 * a, 0)]
            else:
                p = [(-0.62 - 0.27 * a * m, 0), (0.27 * a, 0), (0.62 - 0.27 * a * m, 0)]
            p = [(x + u, y + v) for u, v in p]
            c.path(p, width=2.2, color=GREY)
            for q, s in zip(p, "OCO"):
                elements.atom(c, q, s, r=0.21, show="none")
            c.segment((x - 0.9, y - 0.75), (x + 0.9, y - 0.75), width=0.3, color=GREY)
    words(c, 7.0, 0.35, "The swings are drawn far too wide.", size=SMALL, color=GREY)
