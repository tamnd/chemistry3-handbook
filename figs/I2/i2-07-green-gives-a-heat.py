"""I2, Chapter 7, fig:hmp-green. From the first band of nickel(II) in water to a heat in four steps."""

from _i2_07 import AIMS, BETWEEN, HUE, WRONG, fill, frame, np, page, panel, say, seats
from chb.figlib import FULL, figure


@figure("i2-07-green-gives-a-heat", size=(FULL, 2.75), aspect="auto", kind="story",
        alt="Four panels. One: three bands of nickel with water at 8500, 13,800 and 25,300 per centimetre, the first marked. Two: the first band is the distance of the shelves. Three: six electrons down and two up give 1.2 gaps. Four: 1.2 times 8500 is "
            "10,200 per centimetre, which is 122 kJ/mol.")
def green_gives_a_heat(c):
    page(c, FULL, 2.75)
    x0 = [0.1 + 3.35 * k for k in range(4)]
    for k, words in enumerate(("1  read the band", "2  it is the gap", "3  count the seats", "4  change the unit")):
        panel(c, x0[k], 0.1, x0[k] + 3.2, 6.85)
        say(c, x0[k] + 1.6, 6.5, words, bold=True)
    g = frame(c, (5000, 29000), (0, 1.2), (0.35, 1.7, 3.1, 5.6))
    e = np.linspace(5000, 29000, 160)
    y = sum(h * np.exp(-(((e - m) / w) ** 2)) for m, w, h in ((8500, 1500, 0.55), (13800, 1900, 0.5), (25300, 2300, 1.0)))
    c.path([g(*p) for p in zip(e, y, strict=True)], color=HUE["Ni"], width=1.8)
    c.segment(g(5000, 0), g(29000, 0), width=1.0)
    x = g(8500, 0)[0]
    c.arrow((x, 4.6), (x, 3.75), color=WRONG, width=1.4)
    say(c, x + 0.1, 4.95, "first", hue=WRONG, small=True)
    for v, words in ((8500, "8500"), (25300, "25,300")):
        say(c, g(v, 0)[0], 1.35, words, small=True)
    c.label((1.7, 0.75), r"\mathrm{cm^{-1}}", pos="center", gap=0, color="muted")
    x = x0[1] + 1.3
    for y, n, hue in ((2.1, 3, BETWEEN), (4.9, 2, AIMS)):
        for k in range(n):
            a = x - n * 0.27 + 0.54 * k
            c.segment((a + 0.04, y), (a + 0.5, y), color=hue, width=2.4)
    c.arrow((x, 3.5), (x, 4.75), width=1.1)
    c.arrow((x, 3.5), (x, 2.25), width=1.1)
    say(c, x + 0.15, 3.5, "8500", pos="right", bold=True)
    c.label((x0[1] + 1.6, 0.75), r"\Delta_\mathrm{o}", pos="center", gap=0)
    seats(c, x0[2] + 1.6, 2.0, fill(8), w=0.6, gap=2.4)
    c.label((x0[2] + 1.6, 0.75), r"6 \times 0.4 - 2 \times 0.6 = 1.2", pos="center", gap=0, size="footnotesize")
    x = x0[3] + 1.6
    c.label((x, 5.2), r"1.2 \times 8500", pos="center", gap=0)
    c.label((x, 4.5), r"= 10{,}200\ \mathrm{cm^{-1}}", pos="center", gap=0)
    c.arrow((x, 4.1), (x, 3.1), width=1.3)
    c.label((x + 0.15, 3.6), r"\times 0.01196", pos="right", gap=0, size="footnotesize", color="muted")
    say(c, x, 2.6, "122 kJ/mol", bold=True, hue=HUE["Ni"])
    say(c, x, 0.75, "a heat from a colour", small=True)
