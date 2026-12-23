"""A2, Chapter 12, fig:hnd-helper-makes-two. The two hands of butan-2-ol with one hand of the helper acid give two diastereomers."""

from _a2_12 import FULL, GREY, ONE, OTHER, draw, figure, it, letter, page, record, star, tint, words

PAIRS = (("R", "butan-2-ol-r", "mosher-ester-butan-2-yl-r-s", ONE), ("S", "butan-2-ol-s", "mosher-ester-butan-2-yl-s-s", OTHER))


@figure("a2-12-helper-makes-two", size=(FULL, 3.35), aspect="auto", kind="structure",
        alt="Two rows. Above: R butan-2-ol and an arrow with the words S acid lead to the ester R,S. Below: S butan-2-ol and the same acid lead to the ester S,S. The part "
            "of the helper lies on a grey field and looks the same in both rows. Only the bond at the centre of the alcohol differs, a wedge against a broken wedge.")
def two(c):
    page(c, FULL, 3.35)
    for k, (own, free, ester, ink) in enumerate(PAIRS):
        y = 6.45 - 4.25 * k
        a, e = record(free), record(ester)
        assert letter(a, 3) == own and letter(e, 3) == own and letter(e, 8) == "S"
        d = draw(c, a, 2.0, y + 0.1, 0.85)
        star(c, d.atom(3), 0.2, ink)
        words(c, 2.0, y - 1.45, it(own, "butan-2-ol"), ink)
        c.arrow((4.1, y), (6.5, y), color="ink", width=1.2)
        words(c, 5.3, y + 0.35, f"+ {it('S')} acid")
        words(c, 5.3, y - 0.35, "$-\\,\\mathrm{H_2O}$", "mutedtext")
        d = draw(c, e, 9.9, y + 0.1, 0.78)
        x = d.atom(5)[0] - 0.32
        c.rounded_rect(7.05, y - 1.55, x, y + 1.95, 0.15, color=None, fill=tint(GREY, 0.88), layer=0)
        star(c, d.atom(3), 0.2, ink)
        star(c, d.atom(8), 0.2, GREY)
        words(c, 12.55, y + 1.5, rf"\emph{{{own}}},\,\emph{{S}}", ink)
    c.segment((0.2, 4.32), (13.2, 4.32), color="light", width=0.8)
