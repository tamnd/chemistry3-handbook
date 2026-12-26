"""F7, Chapter 10, fig:cmb-water-diagram. The levels of water, with lines only between equal rows."""

from _f7_10 import MIRROR, TURN, page, shelf, small_row, tie

from chb.figlib import FULL, figure

FILLED = {("A1", 2): 32.4, ("B2", 1): 18.7, ("A1", 3): 14.8, ("B1", 1): 12.6}    # refs/marie2024, in eV
INK = {"A1": TURN, "B2": MIRROR, "B1": "#15803D"}


@figure("f7-10-water-diagram-by-rows", size=(FULL, 3.6), kind="drawing",
        alt="Three columns of levels. At the left the oxygen atom: 2s of the row a1, and 2p with b1, a1 and b2. At the right the hydrogen atoms with a1 and b2. In the middle water from below: 2a1 at 32.4, 1b2 at 18.7, 3a1 at 14.8 and 1b1 at 12.6 electronvolts, each with two electrons, and two empty levels on top, 4a1 and 2b2. Lines of one colour join equal rows. The level 1b1 has a line to the oxygen atom only.")
def water(c):
    page(c, FULL, 3.6)

    def y(e):
        return 0.95 + (32.4 - e) * 0.245

    for x, word in ((2.2, "oxygen atom"), (6.75, "water"), (11.4, "two hydrogen atoms")):
        c.text((x, 8.8), word)
    left = {"2s": ("A1", 1.35, "2\\mathrm{s}"), "b1": ("B1", y(13.0), "2\\mathrm{p}_x"), "a1": ("A1", y(14.6), "2\\mathrm{p}_z"), "b2": ("B2", y(16.2), "2\\mathrm{p}_y")}
    ends = {k: shelf(c, 1.7, h, 1.0, rf"{t}\;\; {small_row(r)}", side="left", color=INK[r])[1] for k, (r, h, t) in left.items()}
    right = {"A1": shelf(c, 10.9, y(15.9), 1.0, small_row("A1") + r"\;\;(1, 1)", color=INK["A1"])[0], "B2": shelf(c, 10.9, y(13.9), 1.0, small_row("B2") + r"\;\;(1, -1)", color=INK["B2"])[0]}
    level = {**{k: y(e) for k, e in FILLED.items()}, ("A1", 4): 7.2, ("B2", 2): 8.0}
    for (r, n), h in level.items():
        e = FILLED.get((r, n))
        shelf(c, 6.0, h, 1.5, electrons=2 if e else 0, color=INK[r])
        c.label((7.65, h), small_row(r, n), pos="right", gap=0, size="small", color=INK[r])
        c.text((5.85, h), f"{e:.1f}" if e else "empty", pos="left", gap=0, size="footnotesize", color="mutedtext")
        for k, (own, *_) in left.items():
            if own == r:
                tie(c, ends[k], (4.9, h), color=INK[r], width=0.8)
        if r in right:
            tie(c, right[r], (8.45, h), color=INK[r], width=0.8)
    c.text((5.1, 0.35), "price of one electron, in eV", size="small", color="mutedtext")
