"""O1, Chapter 11, fig:cjg-cold-and-warm. The shares of the two products at four temperatures, from two open textbooks."""

from _o1_11 import FAR, NEAR, SHARES_A, SHARES_B, page, tint, words

from chb.figlib import FULL, figure

H = 2.5
ROWS = [(-15, "W", SHARES_B), (0, "M", SHARES_A), (0, "W", SHARES_B), (40, "M, W", SHARES_A), (60, "W", SHARES_B)]
assert SHARES_A[40] == SHARES_B[40]


@figure("o1-11-cold-and-warm", size=(FULL, H), aspect="auto", kind="graph",
        alt="Five bars, each cut into the share of the near product and that of the far product. Minus 15 degrees: 70 and 30. 0 degrees: 71 and 29 "
            "in one book, 60 and 40 in the other. 40 degrees: 15 and 85 in both. 60 degrees: 10 and 90.")
def shares(c):
    page(c, FULL, H)
    x0, per = 3.3, 9.7 / 100
    words(c, x0, 5.95, "near product, 1,2", NEAR, "right")
    words(c, x0 + 100 * per, 5.95, "far product, 1,4", FAR, "left")
    for k, (celsius, book, source) in enumerate(ROWS):
        y = 5.15 - 1.02 * k
        near, far = source[celsius]
        assert near + far == 100
        words(c, 1.55, y, f"{celsius} °C".replace("-", "\u2212"), pos="left")
        words(c, 1.75, y, f"({book})", "mutedtext", "right")
        c.rounded_rect(x0, y - 0.3, x0 + near * per, y + 0.3, 0.02, fill=tint(NEAR, 0.6), color=NEAR, width=0.8)
        c.rounded_rect(x0 + near * per, y - 0.3, x0 + 100 * per, y + 0.3, 0.02, fill=tint(FAR, 0.6), color=FAR, width=0.8)
        words(c, x0 + near * per / 2, y, str(near))
        words(c, x0 + (near + far / 2) * per, y, str(far))
