"""O2, Chapter 2, fig:add-lapworth. Two pictures of one reaction, what each foretells, and what Lapworth saw. A table of ideas: no
substance, no amount and no way to do it."""

from _o2_02 import CENTRE, FULL, card, cross, figure, hook, page, say, tint

H = 2.55


@figure("o2-02-what-1903-saw", size=(FULL, H), aspect="auto", kind="drawing",
        alt="A table with two rows and three columns. Row one, a trace of base: if the whole molecule adds, it is no faster; if the ion adds first, it is faster; Lapworth "
            "saw that the yellow faded sooner. Row two, a strong acid: if the whole molecule adds, it is not held back; if the ion adds first, it is held back; "
            "Lapworth saw that the yellow stayed. The first picture has two crosses and the second one has two hooks.")
def lapworth(c):
    page(c, FULL, H)
    xs, w = (4.0, 7.6, 11.4), (3.7, 3.3, 4.0)
    for x, v, a, b, k in zip(xs, w, ("Picture 1:", "Picture 2:", "What he saw:"), ("the whole molecule adds", "the ion adds first", "the colour as a clock"), ("#6B7280", "#6B7280", CENTRE)):
        c.rounded_rect(x - v / 2 + 0.02, 5.2, x + v / 2 - 0.02, 6.35, 0.1, color=None, fill=tint(k, 0.86))
        say(c, x, 6.0, a, b)
    for y, name, one, two, saw in ((3.85, ("with a trace", "of base"), "no faster", "faster", ("the yellow", "fades sooner")),
                                   (1.6, ("with a", "strong acid"), "not held back", "held back", ("the yellow", "stays"))):
        card(c, 0.05, y - 1.0, 13.4, y + 1.0)
        say(c, 1.2, y + 0.2, *name)
        say(c, xs[0], y + 0.35, one)
        cross(c, xs[0], y - 0.35, 0.18)
        say(c, xs[1], y + 0.35, two)
        hook(c, xs[1], y - 0.35, 0.22)
        for i in range(5):
            u = xs[2] - 1.6 + 0.8 * i
            fade = min(0.97, 0.25 + (0.18 if y > 3 else 0.0) * i)
            c.rounded_rect(u - 0.28, y - 0.05, u + 0.28, y + 0.75, 0.05, color="ink", width=0.7, fill=tint("#D9A400", fade))
        say(c, xs[2], y - 0.45, " ".join(saw))
