"""M1, Chapter 3, fig:avg-column. Two sorts of coils run through a column: four moments of one run."""

from _m1_03 import FULL, GEL, GREY, LIQUID, MASS, NUM, bold, coil, figure, page, places, rect, say

# the middle of the group of the large and of the small coils: 1 is the top of the column and 0 its lower end
MOMENTS = [("start", 0.95, 0.95), ("on the way", 0.42, 0.68), ("the large ones leave", -0.12, 0.42), ("the small ones leave", None, -0.12)]


@figure("m1-03-column-in-four-moments", size=(FULL, 3.1), aspect="auto", kind="story",
        alt="The same column four times. First large orange and small blue coils are together at the top. Then the orange ones are ahead. Then the orange ones drip out at the bottom while the blue ones are still in the middle. In the last picture the "
            "blue ones drip out.")
def column(c):
    page(c, FULL, 3.1)
    y0, y1 = 1.9, 6.3
    for k, (words, big, small) in enumerate(MOMENTS):
        x = 1.65 + 3.36 * k
        rect(c, x - 0.75, y0, x + 0.75, y1 + 0.5, None, LIQUID, 0)
        for j, (a, b) in enumerate(places(70, (x - 0.55, y0 + 0.2, x + 0.55, y1 - 0.15), 20, 0.4)):
            c.circle((a, b), 0.18, n=20, color="#C9B78A", fill=GEL, width=0.7)
            assert j < 20
        for s in (-1, 1):
            c.path([(x + s * 0.75, y1 + 0.75), (x + s * 0.75, y0), (x + s * 0.12, y0 - 0.35), (x + s * 0.12, y0 - 0.55)], color=GREY, width=1.4)
        for at, ink, r, n in ((small, NUM, 0.13, 6), (big, MASS, 0.27, 3)):
            if at is None:
                continue
            for j in range(n):
                if at < 0:
                    a, b = x + (0, 0.02, -0.02, 0, 0.02, -0.02)[j], y0 - 0.45 - (0.34 if n > 3 else 0.62) * j - (0.05 if n > 3 else 0.2)
                    if b < 0.25:
                        continue
                else:
                    a = x + (-0.42 + 0.84 * j / (n - 1))
                    b = y0 + (y1 - y0) * at + (0.16, -0.16)[j % 2] + (0 if n > 3 else 0.22 if at > 0.9 else 0)
                coil(c, a, b, r, 40 + j, ink, 1.3)
        say(c, x + 0.95, 1.2 if k > 1 else 1.2, [bold(str(k + 1))], pos="right", color=GREY, size="small")
        say(c, x, 7.35, bold(words))
