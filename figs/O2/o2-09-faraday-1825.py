"""O2, Chapter 9, fig:bnz-faraday. The oil from the lamp gas in 1825, and forty years without a drawing."""

from _o2_09 import BRICK, OUT, ask, drop, page, sticks, words

from chb.figlib import FULL, figure, tint

H = 2.65


@figure("o2-09-faraday-1825", size=(FULL, H), aspect="auto", kind="story",
        alt="Three pictures on a line of time. In 1825 a street lamp burns with gas, and beside it is a small closed bottle with a little oil from the gas. For forty years there is only a "
            "question mark. In 1865 the first ring for it is printed.")
def faraday(c):
    page(c, FULL, H)
    line = 0.95
    c.path([(0.4, line), (13.1, line)], color="muted", width=1.6, arrow="->")
    for x, t in ((3.0, "1825"), (11.0, "1865")):
        c.path([(x, line - 0.14), (x, line + 0.14)], color="ink", width=1.4)
        words(c, x, line - 0.5, t)
    # the lamp
    x = 1.7
    c.path([(x, line + 0.15), (x, 4.6)], color="ink", width=2.4)
    c.path([(x - 0.35, line + 0.15), (x + 0.35, line + 0.15)], color="ink", width=2.4)
    c.polygon([(x - 0.3, 4.6), (x + 0.3, 4.6), (x + 0.5, 5.7), (x - 0.5, 5.7)], fill=tint("#F59E0B", 0.75), color="ink", width=1.1, layer=0)
    c.polygon([(x - 0.6, 5.7), (x + 0.6, 5.7), (x, 6.25)], fill=tint("ink", 0.4), color="ink", width=1.0)
    drop(c, x, 5.5, -0.75, 0.42, "#D97706", 0.1)
    words(c, 2.45, 5.2, "gas from hot oil", pos="right")
    # the bottle with the rest
    x, y = 3.9, 1.25
    c.polygon([(x - 0.6, y), (x + 0.6, y), (x + 0.6, y + 0.65), (x - 0.6, y + 0.65)], fill=tint(OUT, 0.55), color=None, layer=0)
    c.path([(x - 0.2, y + 2.15), (x - 0.2, y + 1.6), (x - 0.6, y + 1.25), (x - 0.6, y), (x + 0.6, y), (x + 0.6, y + 1.25), (x + 0.2, y + 1.6), (x + 0.2, y + 2.15)], color="ink", width=1.3)
    c.rounded_rect(x - 0.17, y + 1.95, x + 0.17, y + 2.4, 0.04, fill="#B08968", color="ink", width=0.8)
    words(c, 4.75, 2.1, "an oily rest", OUT, "right")
    words(c, 4.75, 1.6, "carbon and hydrogen", "muted", "right")
    ask(c, 8.3, 3.3, 1.5)
    words(c, 8.3, 4.75, "forty years", "muted")
    sticks(c, 11.0, 3.35, 6, (0, 2, 4), bondlength=1.15, colour=BRICK, width=1.6)
    words(c, 11.0, 5.2, "the first ring")
