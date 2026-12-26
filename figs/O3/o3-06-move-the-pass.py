"""O3, Chapter 6: move the pass."""

from _o3_06 import GREY, MARK, PASS, Land, lines, page, the_map, words

from chb.figlib import FULL, figure


@figure("o3-06-move-the-pass", size=(FULL, 2.95), aspect="auto", kind="phase-map",
        alt="The map with the upper edge lowered by 30 kilojoule per mole. The ring stands at 0.35 for C-H and 0.54 for C-X. Three open rings show other places: near "
            "the middle for no change, toward the cation for a much better leaving group, and nearer to the start when both corners "
            "are lower.")
def move_the_pass(c):
    page(c, FULL, 2.95)
    at = the_map(c, 2.4, 0.85, 5.9, Land(30, 0))
    for (d, e), name in (((0, 0), "1"), ((60, 0), "2"), ((60, 60), "3")):
        p = at(*Land(d, e).top())
        c.circle(p, 0.19, fill="white", color=GREY, width=1.0, layer=MARK)
        c.text(p, name, gap=0)
    words(c, 2.4, 7.03, "cation")
    words(c, 8.3, 0.53, "carbanion")
    lines(c, 8.8, 6.0, ["the road and its ring:", "leaving group better", "by 30 kJ/mol"], PASS, "right")
    for k, rows in enumerate((["1: no change"], ["2: leaving group", "better by 60"], ["3: leaving group and", "base, each by 60"])):
        lines(c, 8.8, (4.55, 3.75, 2.6)[k], rows, pos="right")
