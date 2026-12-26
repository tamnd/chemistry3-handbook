"""F7, Chapter 10, fig:cmb-ammonia-diagram. The levels of ammonia, with lines only between equal rows."""

from _f7_10 import MIRROR, TURN, page, shelf, small_row, tie

from chb.figlib import FULL, figure

FILLED = {("A1", 2): 26.8, ("E", 1): 16.6, ("A1", 3): 10.93}                     # refs/marie2024, in eV; the first is computed
INK = {"A1": TURN, "E": MIRROR}


@figure("f7-10-ammonia-diagram-by-rows", size=(FULL, 3.6), kind="drawing",
        alt="Three columns of levels. At the left the nitrogen atom: 2s of the row a1, 2p along z of a1, and the pair 2p along x and y of e. At the right the hydrogen atoms: a pair e and one a1. In the middle ammonia from below: 2a1 at 26.8, the pair 1e at 16.6 with four electrons, and 3a1 at 10.93 electronvolts. On top two empty levels, 4a1 and the pair 2e. Lines of one colour join equal rows.")
def ammonia(c):
    page(c, FULL, 3.6)

    def y(e):
        return 1.1 + (26.8 - e) * 0.31

    for x, word in ((2.4, "nitrogen atom"), (6.75, "ammonia"), (11.4, "three hydrogen atoms")):
        c.text((x, 8.75), word)
    left = {"2s": ("A1", 1.75, r"2\mathrm{s}"), "a1": ("A1", y(13.0), r"2\mathrm{p}_z"), "e": ("E", y(14.8), r"2\mathrm{p}_{x,y}")}
    ends = {k: shelf(c, 1.9, h, 1.0, rf"{t}\;\; {small_row(r)}", side="left", color=INK[r], many=2 if r == "E" else 1)[1] for k, (r, h, t) in left.items()}
    right = {"A1": shelf(c, 10.9, y(15.4), 1.0, small_row("A1"), color=INK["A1"])[0], "E": shelf(c, 10.9, y(13.4), 1.0, small_row("E"), color=INK["E"], many=2)[0]}
    level = {**{k: y(e) for k, e in FILLED.items()}, ("A1", 4): 7.1, ("E", 2): 7.95}
    for (r, n), h in level.items():
        e, many = FILLED.get((r, n)), 2 if r == "E" else 1
        shelf(c, 6.0, h, 1.5, electrons=2 * many if e else 0, many=many, color=INK[r])
        c.label((7.65, h), small_row(r, n), pos="right", gap=0, size="small", color=INK[r])
        c.text((5.85, h), f"{e:g}" if e else "empty", pos="left", gap=0, size="footnotesize", color="mutedtext")
        for k, (own, *_) in left.items():
            if own == r:
                tie(c, ends[k], (4.85, h), color=INK[r], width=0.8)
        tie(c, right[r], (8.35, h), color=INK[r], width=0.8)
    c.text((5.1, 0.45), "price of one electron, in eV", size="small", color="mutedtext")
