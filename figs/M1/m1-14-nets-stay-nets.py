"""M1, Chapter 14: a net with links that stay and a net with links that change partners."""

from _m1_14 import GREY, MARK, RADICAL, arrow, lines, page, panel, words, worm

from chb.figlib import FULL, figure

H = 3.0


@figure("m1-14-nets-stay-nets", size=(FULL, H), aspect="auto", kind="particles",
        alt="Two rows of three pictures: cold, warm and pulled, cold again. In each picture four chains are held by nine links. Above, the "
             "links lean over when the net is pulled, and after it the net has its first shape. Below, the links change to new partners when "
             "it is warm. They stand upright again, and the net keeps the new shape.")
def nets(c):
    page(c, FULL, H)
    def net(x, y, shift, lean, ink):
        for k in range(4):
            worm(c, x + shift * k, x + 2.5 + shift * k, y + 0.55 * k, seed=k + 5, rise=0.07)
        for k in range(3):
            for j in range(3):
                foot = x + 0.35 + 0.85 * j + 0.2 * (k % 2) + shift * (k + (0 if lean else 0.5))
                c.segment((foot, y + 0.55 * k), (foot + (shift if lean else 0), y + 0.55 * (k + 1)), color=ink, width=2.0, layer=MARK)
                for a, b in ((foot, k), (foot + (shift if lean else 0), k + 1)):
                    c.circle((a, y + 0.55 * b), 0.06, fill=ink, color=ink, width=0.4, layer=MARK)


    for x, t in ((3.05, "cold"), (7.0, "warm, and pulled"), (11.3, "cold again")):
        words(c, x, 7.2, t)
    for y, rows, ink in ((4.75, ("links", "that stay"), GREY), (1.25, ("links", "that swap"), RADICAL)):
        panel(c, 0.1, y - 0.5, 13.3, y + 2.15, ink, k=0.96)
        lines(c, 0.95, y + 0.82, rows, ink if ink != GREY else "ink")
        net(1.8, y, 0.0, False, ink)
        arrow(c, (4.5, y + 0.82), (5.1, y + 0.82), "muted")
        net(5.2, y, 0.36, ink == GREY, ink)
        arrow(c, (8.85, y + 0.82), (9.4, y + 0.82), "muted")
        net(9.5, y, 0.0 if ink == GREY else 0.36, False, ink)
    words(c, 6.7, 0.3, "four chains and nine links in each picture", "mutedtext")
