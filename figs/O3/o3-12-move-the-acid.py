"""O3, Chapter 12: move the acid."""

from _o3_12_draw import FULL, page, ACID, model, pass_at, the_map, words, figure


@figure("o3-12-move-the-acid", size=(FULL, 2.85), aspect="auto", kind="graph",
        alt="Three square maps with lines of equal height, for a weak, a middle and a strong acid. The pass slides down on "
            "the map, from 0.59 to 0.41 of the broken bond, while the proton stays about half over.")
def move_the_acid(c):
    page(c, FULL, 2.85)
    for j, (name, pull) in enumerate((("weak acid", -40), ("middle", 0), ("strong acid", 40))):
        x0 = 0.95 + 4.35 * j
        at = the_map(c, x0, 1.75, 3.7, pull, 15, names=False)
        px, py = pass_at(pull)
        p = at(px, py)
        c.path([(p[0], 1.75), p, (x0, p[1])], color=ACID, width=0.8, dash="dashed", layer=4)
        c.circle(p, 0.12, fill="white", color=ACID, width=1.5, layer=6)
        words(c, x0 + 1.85, 6.6, name)
        words(c, x0 + 1.85, 6.1, {-40: "the right side is up", 0: "", 40: "the right side is down"}[pull] or "the map of before", "mutedtext")
        words(c, p[0], 1.45, f"{px:.2f}", ACID)
        words(c, x0 - 0.12, p[1], f"{py:.2f}", ACID, pos="left")
    words(c, 6.8, 0.95, "to the right: the proton goes over; up: the bond breaks")
    model(c, 13.4, 0.25)
