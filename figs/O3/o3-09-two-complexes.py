"""O3, Chapter 9, fig:cuh-two-complexes. One helper holds one alkene with the one side or with the other."""

from _o3_09 import A_INK, B_INK, GREY, R, both, page, say, tint

from chb.figlib import FULL, figure


@figure("o3-09-two-complexes", size=(FULL, 2.75), kind="drawing",
        alt="Two drawings of the same helper, a block with a notch and a metal atom M. In the common complex X the flat alkene shows its "
            "side 1 to the metal, and an arrow leads to the product S. In the rare complex Y the alkene is turned over and shows its side "
            "2, and an arrow leads to the product R. A balance stands between the two.")
def views(c):
    page(c, FULL, 2.75)
    for x, name, words, side, prod, ink, sign in ((3.0, "X", "complex X, common", "side 1", "S", A_INK, 1), (10.4, "Y", "complex Y, rare", "side 2", "R", B_INK, -1)):
        say(c, x, 6.65, words, color=ink)
        c.path([(x - 1.9, 2.75), (x + 1.9, 2.75), (x + 1.9, 4.3), (x + 1.1, 4.3), (x + 0.75, 3.75), (x - 0.75, 3.75), (x - 0.75, 4.75), (x - 1.9, 4.75)],
               closed=True, color=GREY, width=1.3, fill=tint(GREY, 0.85))
        say(c, x - 0.0, 3.15, "helper", color="mutedtext")
        c.circle((x + 0.15, 4.12), 0.32, n=60, fill="#D6B656", color="ink", width=0.8)
        say(c, x + 0.15, 4.12, "M")
        up, down = tint(ink, 0.35), tint(ink, 0.85)
        y = 5.0
        for y1, y2, fill in ((y, y + 0.17, down if sign > 0 else up), (y - 0.17, y, up if sign > 0 else down)):
            c.path([(x - 0.95, y1), (x + 1.25, y1), (x + 1.25, y2), (x - 0.95, y2)], closed=True, color=ink, width=0.8, fill=fill)
        for u, t in ((-0.95, "a" if sign > 0 else "b"), (1.25, "b" if sign > 0 else "a")):
            c.segment((x + u, y), (x + u + (0.35 if u > 0 else -0.35), y + 0.4), color=ink, width=1.1)
            say(c, x + u + (0.55 if u > 0 else -0.55), y + 0.55, t, color=ink)
        say(c, x + 1.45, y - 0.32, side, pos="right", color=ink, size="footnotesize")
        c.arrow((x, 2.55), (x, 1.35), color=ink, width=1.3)
        say(c, x + 0.25, 1.95, "+ hydrogen", pos="right", color="mutedtext")
        say(c, x, 0.85, f"product {prod}", color=ink)
    both(c, (6.1, 4.2), 1.2, 0.8)
    say(c, 6.7, 4.75, "let go, turn,", color="mutedtext")
    say(c, 6.7, 3.6, "sit down", color="mutedtext")
    say(c, 6.7, 0.3, "Drawing with letters: no real molecule.", color="mutedtext", size="footnotesize")
