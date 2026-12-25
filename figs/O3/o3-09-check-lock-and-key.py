"""O3, Chapter 9, fig:cuh-check-lock-and-key. Three stories and three invented catalysts."""

from _o3_09 import GREY, INKS, R, model, page, say, tint

from chb.figlib import FULL, figure


@figure("o3-09-check-lock-and-key", size=(FULL, 2.55), kind="drawing",
        alt="On the left three stories. 1: the common complex gives the product. 2: the lower pass gives the product. 3: the rare complex "
            "always gives the product. On the right a table. Catalyst 1: common complex X, side S, 10 to 1; product 90 percent R. Catalyst "
            "2: common complex X, side S, 4 to 1; product 85 percent S. Catalyst 3: X and Y 1 to 1; product 95 percent R.")
def views(c):
    page(c, FULL, 2.55)
    for k, (n, lines) in enumerate((("1", ("The common complex", "gives the product.")), ("2", ("The lower pass", "gives the product.")), ("3", ("The rare complex always", "gives the product.")))):
        y = 5.2 - 1.75 * k
        c.rounded_rect(0.1, y - 0.75, 5.2, y + 0.75, 0.12, color=INKS[k], width=1.0, fill=tint(INKS[k], 0.92))
        say(c, 0.4, y, r"\textbf{" + n + "}", pos="right", color=INKS[k], size="large")
        for i, t in enumerate(lines):
            say(c, 1.0, y + 0.22 - 0.45 * i, t, pos="right")
    xs = (6.0, 8.0, 11.2)
    for x, t in zip(xs, ("catalyst", "complexes X : Y", "product"), strict=True):
        say(c, x, 5.55, t, pos="right", color="mutedtext")
    c.segment((5.9, 5.2), (13.3, 5.2), color=GREY, width=0.8)
    for k, row in enumerate((("1", "10 : 1", "90 \\% R"), ("2", "4 : 1", "85 \\% S"), ("3", "1 : 1", "95 \\% R"))):
        y = 4.6 - 0.85 * k
        for x, t in zip(xs, row, strict=True):
            say(c, x, y, t, pos="right")
    c.segment((5.9, 2.4), (13.3, 2.4), color=GREY, width=0.8)
    say(c, 6.0, 1.8, "X would give S, and Y would give R.", pos="right")
    model(c, 13.3, 0.4)
