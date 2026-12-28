"""T4, Chapter 9, fig:crk-lab-chain-with-cards. The sixteen cards of the game to copy."""

from _t4_09 import FULL, GREY, figure, page, tint, words

H = 2.9
CARDS = [(r"$\mathrm{CH_3{-}CH_3}$", "ethane", "#465B73")] * 10 + [(r"$\mathrm{CH_3}\,\bullet$", "methyl", "#B45309")] * 2 + [(r"$\mathrm{CH_3{-}CH_2}\,\bullet$", "ethyl", "#0F6868")] * 2 \
    + [(r"$\mathrm{H}\,\bullet$", "hydrogen", "#6D28D9")] * 2


@figure("t4-09-lab-chain-with-cards", size=(FULL, H), kind="drawing",
        alt="Sixteen cards in three rows: ten ethane, two methyl radicals, two ethyl radicals and two hydrogen atoms. The cards of the radicals have a dot.")
def views(c):
    page(c, FULL, H)
    for k, (formula, name, ink) in enumerate(CARDS):
        row, col = (k // 5, k % 5) if k < 10 else (2, k - 10)
        w = 2.35 if k < 10 else 1.95
        x, y = 0.35 + (w + 0.2) * col, 5.0 - 2.3 * row
        c.rounded_rect(x, y, x + w, y + 1.95, 0.12, fill=tint(ink, 0.92), color=ink, width=1.1)
        c.text((x + w / 2, y + 1.2), formula, pos="center")
        words(c, x + w / 2, y + 0.5, name, colour=ink)
    assert len(CARDS) == 16 and GREY
