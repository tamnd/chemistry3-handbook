"""O3, Chapter 7, fig:ham-drug-line. What is measured, which rulers are used and what each one costs, without a molecule."""

from _o3_07 import FILL, FULL, GREY, META, PARA, figure, page, say, tint


@figure("o3-07-drug-line", size=(FULL, 2.2), aspect="auto", kind="map",
        alt="A table with two rows and three columns. In the 1930s the rate of a reaction was measured, with one ruler, sigma, and one slope. "
            "Around 1960 it was what a substance does in a living thing, with sigma and a second ruler for the way from water into oil, and "
            "with several slopes. Below both stands the question whether the new number earns its place.")
def drug_line(c):
    page(c, FULL, 2.2)
    xs = (0.15, 2.05, 6.45, 10.75)
    for x, t in zip(xs[1:], ("what is measured", "the rulers", "the fit"), strict=True):
        say(c, x + 0.15, 5.2, t, "mutedtext", "right")
    rows = ((4.0, "1930s", ("the rate of", "a reaction"), (r"$\sigma$, the guest", ""), "one slope", META),
            (2.4, "about 1960", ("what a substance does", "in a living thing"), (r"$\sigma$, and the way", "from water into oil"), "several slopes", PARA))
    for y, when, what, ruler, fits, colour in rows:
        c.rounded_rect(xs[1], y - 0.62, 13.3, y + 0.62, 0.1, color=colour, width=0.9, fill=tint(colour, 0.92), layer=FILL)
        say(c, xs[0], y, when, colour, "right")
        for x, pair in ((xs[1], what), (xs[2], ruler)):
            for d, t in zip((0.22, -0.22) if pair[1] else (0,), pair, strict=False):
                c.text((x + 0.15, y + d), t, color="ink", pos="right", gap=0)
        say(c, xs[3] + 0.15, y, fits, pos="right")
    c.arrow((7.7, 3.35), (7.7, 3.05), color=GREY, width=1.0)
    say(c, 6.73, 0.9, "each time the same question: does the new number earn its place?", "accent")
