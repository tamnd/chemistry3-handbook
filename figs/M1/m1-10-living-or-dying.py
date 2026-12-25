"""M1, Chapter 10: living or dying."""

from _m1_10 import ONE, TWO, lines, page, spread, tint, two_flasks, words

from chb.figlib import FULL, figure


H = 3.0


@figure("m1-10-living-or-dying", size=(FULL, H), aspect="auto", kind="particles",
        alt="Two flasks after step 1 and step 10, each chain a bar. Left: forty bars, tiny after step 1 and all near ten units after step 10. Right: four finished "
            "bars after step 1 and forty after step 10, from one unit to more than thirty.")
def living_or_dying(c):
    page(c, FULL, H)
    left, right = two_flasks()
    words(c, 4.1, 7.25, "all begin together", ONE)
    words(c, 10.4, 7.25, "four new ones in each step", TWO)
    for y, k, high in ((4.95, 1, 0.055), (1.0, 10, 0.055)):
        lines(c, 0.55, y + 0.7, ("step", str(k)), "mutedtext")
        for x0, chains, colour in ((1.3, left[k - 1], ONE), (7.6, right[:4 * k], TWO)):
            c.segment((x0, y), (x0 + 5.6, y), color="ink", width=0.9)
            for j, n in enumerate(chains):
                x = x0 + 0.14 * j + 0.02
                if n:
                    c.polygon([(x, y), (x + 0.1, y), (x + 0.1, y + high * n), (x, y + high * n)], fill=colour if colour == ONE else tint(TWO, 0.35), color=colour, width=0.4)
            m, d = spread(chains)
            words(c, x0 + 2.8, y - 0.4, f"mean {m:.0f}, Đ {d:.2f}", "mutedtext")
