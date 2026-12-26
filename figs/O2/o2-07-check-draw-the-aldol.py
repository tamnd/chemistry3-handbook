"""O2, Chapter 7, fig:ald-check-draw. Three aldehydes that meet themselves."""

from _o2_07 import FULL, chain, fields, figure, page, panel, say, tag

H = 1.35


@figure("o2-07-check-draw-the-aldol", size=(FULL, H), aspect="auto", kind="structure",
        alt="Three fields with one aldehyde each. A: propanal, three carbon atoms in a row with CHO at the end. B: butanal, four in a row. C: 2-methylpropanal, a chain of three with a methyl branch at the carbon atom beside CHO.")
def draw(c):
    page(c, FULL, H)
    for b, letter, text, name in zip(fields(c, 2.54 * H, 1, 3), "ABC", ("C C C(=O)", "C C C C(=O)", "C C(C) C(=O)"), ("propanal", "butanal", "2-methylpropanal"), strict=True):
        panel(c, *b)
        tag(c, letter, b[0] + 0.35, b[3] - 0.4)
        chain(c, text, (b[0] + b[2]) / 2 + 0.1, 1.75, 0.8)
        say(c, (b[0] + b[2]) / 2, 0.42, name)
