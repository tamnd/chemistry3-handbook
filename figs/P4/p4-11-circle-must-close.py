"""P4, Chapter 11, fig:hel-circle-must-close. Three tests for two circles: the iron salt of the text and the invented ion M."""

from _p4_11 import FORWARD, FULL, card, page, tint

from chb.figlib import figure

ROWS = (("electrons", ("\\text{on: 2 from }2\\,\\mathrm{I^-}", "\\text{off: 2 to }\\mathrm{S_2O_8^{2-}}"),
         ("\\text{on: 1 from X}", "\\text{off: 1 to Y}")),
        ("the metal", ("\\text{start: }2\\,\\mathrm{Fe^{3+}}", "\\text{end: }2\\,\\mathrm{Fe^{3+}}"),
         ("\\text{start: }\\mathrm{M^{3+}}", "\\text{end: }\\mathrm{M^{3+}}")),
        ("the sum", ("\\mathrm{S_2O_8^{2-} + 2\\,I^-}", "\\rightarrow \\mathrm{2\\,SO_4^{2-} + I_2}"),
         ("\\mathrm{X + Y}", "\\rightarrow \\mathrm{X^+ + Y^-}")))


@figure("p4-11-circle-must-close", size=(FULL, 2.6), kind="drawing",
        alt="A table with three rows and three columns. Rows: electrons, the metal, the sum. The circle of iron takes two electrons from two iodide "
            "ions and gives two to a persulfate ion, and the iron is the same at the end. The invented circle takes one from X and gives one to "
            "Y. Each cell has a tick.")
def table(c):
    page(c, FULL, 2.6)
    for x, words in ((1.4, "count"), (5.35, "iron, iodide, persulfate"), (10.75, "the invented ion M")):
        c.text((x, 6.25), words, pos="center", color="muted")
    for i, (name, one, two) in enumerate(ROWS):
        y = 4.1 - 1.95 * i
        c.text((0.2, y + 0.85), name, pos="right", gap=0)
        for x0, x1, words in ((2.55, 8.15, one), (8.35, 13.36, two)):
            card(c, x0, y, x1, y + 1.75, fill=tint(FORWARD, 0.93))
            c.label((x0 + 0.25, y + 1.25), words[0], pos="right", gap=0)
            c.label((x0 + 0.25, y + 0.5), words[1], pos="right", gap=0)
            c.path([(x1 - 0.85, y + 0.85), (x1 - 0.65, y + 0.6), (x1 - 0.3, y + 1.15)], color=FORWARD, width=2.2)
