"""F4, Chapter 3, fig:sal-tile-builder. Aluminium oxide from tiles, step by step. The still twin of
interactive/ion-tiles."""

from _f4_tags import MARK, page
from _f4_tiles import rows, smallest

from chb.figlib import FULL, figure

STEPS = ((1, 1, "the lower row is short"), (1, 2, "the upper row is short"), (2, 2, "the lower row is short"),
         (2, 3, "both rows end here"))


@figure("f4-03-cross-rule-tiles", size=(FULL, 2.3), aspect="auto", kind="particles",
        alt="Four steps with tiles. One aluminium tile of length 3 over one oxide tile of length 2: 3 and 2. With a "
            "second oxide: 3 and 4. With a second aluminium: 6 and 4. With a third oxide: 6 and 6, both rows end at "
            "the same place, and the formula is Al2O3.")
def cross_rule_tiles(c):
    page(c, FULL, 2.3)
    assert smallest(3, 2) == (2, 3)
    unit = 0.62
    for i, (p, q, words) in enumerate(STEPS):
        x, y = (0.2, 7.05)[i % 2], (3.6, 0.75)[i // 2]
        done = 3 * p == 2 * q
        assert words.startswith("both") == done and ("lower" in words) == (3 * p > 2 * q)
        c.text((x, y + 1.7), f"{i + 1}.", pos="right", gap=0, color="muted")
        c.text((x + 0.5, y + 1.7), words, pos="right", gap=0, color=MARK if done else "ink")
        u, _ = rows(c, x, y, ("Al", 3), ("O", -2), p, q, unit=unit, h=0.6)
        for k, n in ((1, 3 * p), (0, 2 * q)):
            c.label((x + 6 * unit + 0.45, y + 0.3 + 0.68 * k), rf"{n}{'+' if k else '-'}", pos="center")
        if done:
            c.segment((u, y - 0.15), (u, y + 1.43), color=MARK, width=1.4, dash="dashed")
            c.label((x + 6 * unit + 1.0, y + 0.64), r"\mathrm{Al_2O_3}", pos="right", gap=0, color=MARK)
