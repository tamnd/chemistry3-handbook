"""S15, Chapter 4, fig:kar-three-days. The three sessions of the congress, from the report of Wurtz (wurtz1860)."""

from _s15 import GREY, MARK, STRUT, box, link, page

from chb.figlib import FULL, figure

DAYS = (("first session", "chair: Weltzien", ["Kekulé explains", "the questions.", "A commission will", "write them down."]),
        ("second session", "chair: Boussingault", ["Three questions", "on atoms, molecules", "and equivalents", "are read out"]),
        ("third session", "chair: Dumas", ["How to write formulas.", "Cannizzaro speaks.", "A wish: letters with", "a bar"]))


@figure("s15-04-three-days", size=(FULL, 2.0), kind="drawing",
        alt="Three boxes in a row, joined by arrows. First session, chair Weltzien: Kekule explains the questions, and a commission will write them down. Second session, chair Boussingault: three questions on atoms, molecules and equivalents are read out. "
            "Third session, chair Dumas: how to write formulas; Cannizzaro speaks; a wish for letters with a bar.")
def days(c):
    page(c, FULL, 2.0)
    at = []
    for k, (day, chair, lines) in enumerate(DAYS):
        x = 2.15 + 4.58 * k
        at.append(box(c, x, 1.75, 3.9, 2.2, lines, colour=MARK if k == 2 else GREY))
        c.text((x, 4.0), STRUT + day, color=MARK)
        c.text((x, 3.5), STRUT + chair)
    link(c, at[0], at[1])
    link(c, at[1], at[2])
