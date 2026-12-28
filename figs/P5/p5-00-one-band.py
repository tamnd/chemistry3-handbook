"""P5, Preface, fig:p5-one-band. The middle of the band of carbon monoxide of 1960, traced from the printed record, and what the volume reads in it."""

from _p5_14 import FULL, RED, figure, page, say, says, strip

H = 3.5
READ = ((1, "the middle", "how stiff the bond is", "4"), (2, "distance of two teeth", "how long the bond is", "3, 5"), (3, "teeth down to the floor", "all light of this place is gone", "10"),
        (4, "a hole, no needle", "along which way the charge swings", "5, 6"), (5, "a small tooth between", "heavier atoms are there too", "5"),
        (6, "how wide a tooth is", "life, crowd and machine", "10, 12"))


def label(c, x, y, n):
    c.circle((x, y), 0.21, color=RED, fill="white", width=1.0)
    say(c, x, y, str(n), pos="center", color=RED, size="footnotesize")


@figure("p5-00-one-band", size=(FULL, H), kind="spectrum",
        alt="A pen curve from 2113 to 2184 waves in a centimetre with deep narrow teeth at equal distances and an empty place near 2143. Six numbered circles stand at things in it, and a list says what each one tells: the middle, how stiff the bond is, Chapter 4; the distance of two teeth, how long the bond is, Chapters 3 and 5; teeth down to the floor, all light of this place is gone, Chapter 10; a hole without a needle, along which way the charge swings, Chapters 5 and 6; a small tooth between, heavier atoms, Chapter 5; the width of a tooth, life, crowd and machine, Chapters 10 and 12.")
def draw(c):
    page(c, FULL, H)
    x = strip(c, "co", 4.25, 3.6, 2112, 2184, range(2120, 2181, 10), strips=["2"], x0=0.5, x1=12.9)
    label(c, x(2143.2), 8.35, 1)
    c.segment((x(2143.2), 8.1), (x(2143.2), 4.2), color=RED, width=0.8, dash="dotted")
    a, b = 2150.86, 2154.60                                       # R(1) and R(2) of the table of 1960, 2150.8565 and 2154.5959
    c.arrow((x(a), 8.05), (x(b), 8.05), color=RED, width=1.0, both=True)
    label(c, x((a + b) / 2), 8.4, 2)
    for n, v in ((3, 2172.76), (5, 2117.4), (6, 2131.63)):
        label(c, x(v), 8.35, n)
    label(c, x(2145.1), 5.4, 4)
    for k, (n, what, tells, where) in enumerate(READ):
        u, v = (0.35, 7.0)[k % 2], 2.72 - 0.95 * (k // 2)
        label(c, u, v, n)
        say(c, u + 0.4, v + 0.2, what, color=RED, size="small")
        say(c, u + 0.4, v - 0.2, f"{tells}: Ch. {where}", size="small")
    say(c, 13.3, 3.45, "more energy, cm⁻¹", pos="left", color="mutedtext", size="footnotesize")
    says(c, 13.3, 0.12, "measured in 1960, traced by us")
