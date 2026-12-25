"""P5, Chapter 9, fig:cfl-two-yellows. Two lights with one colour, and the three answers of the eye."""

from _p5_09 import EYE, FULL, GREY, Frame, W, WAVES, colour, figure, hill, page, say, says, square, strip, tint, two_yellows

H = 3.2


@figure("p5-09-eye-has-three-answers", size=(FULL, H), kind="spectrum",
        alt="Two light spectra side by side. The left one has a single narrow band at 578 nm. The right one has a band at 545 nm and a higher one at 650 nm. The square beside each has the same yellow. Under each spectrum stand three bars, and the bars are the same: two long ones for X and Y and none for Z.")
def draw(c):
    page(c, FULL, H)
    both = two_yellows()
    top = max(b.max() for b in both)
    big = max((EYE @ b).max() for b in both)
    for k, t in enumerate(both):
        x = 0.6 + 6.6 * k
        f = Frame(c, (400, 700), (0, 1.1 * top), (x, 4.2, x + 4.5, 7.0))
        strip(c, x, x + 4.5, 3.9, 4.2)
        c.segment(f(400, 0), f(700, 0), width=0.9)
        keep = WAVES >= 400
        hill(c, f, WAVES[keep], t[keep], "ink", 0.8)
        for nm in (400, 500, 600, 700):
            say(c, f(nm, 0)[0], 3.6, str(nm), pos="center", size="footnotesize")
        square(c, x + 5.25, 5.2, colour(t, True), 0.9)
        say(c, x, 7.4, ("one band", "two bands")[k])
        say(c, x + 5.25, 4.4, "you see", pos="center", size="footnotesize", color="mutedtext")
        for j, (n, v) in enumerate(zip("XYZ", EYE @ t, strict=True)):
            y = 2.75 - 0.5 * j
            say(c, x, y, n)
            if v / big > 0.012:
                c.polygon([(x + 0.5, y - 0.16), (x + 0.5 + 3.6 * v / big, y - 0.16), (x + 0.5 + 3.6 * v / big, y + 0.16), (x + 0.5, y + 0.16)], color=GREY, width=0.7, fill=tint(GREY, 0.6))
            else:
                c.segment((x + 0.5, y - 0.16), (x + 0.5, y + 0.16), color=GREY, width=1.4)
                say(c, x + 0.65, y, "nearly nothing", color="mutedtext", size="footnotesize")
    say(c, 0.6, 0.6, "three answers of the eye; wavelengths in nm", color="mutedtext")
    says(c, W - 0.3, 0.6, "invented lights")
