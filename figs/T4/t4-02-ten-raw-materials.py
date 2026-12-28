"""T4, Chapter 2, fig:fed-ten-raw-materials. Ten boxes with the elements that each raw material gives."""

from _t4_02 import BACK, FULL, RAW, figure, page, tint, words


@figure("t4-02-ten-raw-materials", size=(FULL, 2.9), kind="drawing",
        alt="Ten boxes in two rows. Oil: C, H. Natural gas: H, C. Coal: C, H. Wood and crops: C, H, O. Air: N, O. Water: H, O. Salt: Na, Cl. Sulfur: S. Phosphate rock: P. Ores and stones: metals, Si, Ca. "
            "Each box names an example.")
def views(c):
    page(c, FULL, 2.9)
    for i, (name, gives, use, colour) in enumerate(RAW):
        x, y = 0.15 + 2.68 * (i % 5), 3.85 - 3.55 * (i // 5)
        c.rounded_rect(x, y, x + 2.55, y + 3.3, 0.12, color=colour, width=1.2, fill=tint(colour, 0.93), layer=BACK)
        words(c, x + 1.27, y + 2.8, name)
        c.segment((x + 0.2, y + 2.4), (x + 2.35, y + 2.4), color=colour, width=0.7)
        words(c, x + 1.27, y + 1.6, gives, colour=colour)
        words(c, x + 1.27, y + 0.65, use, colour="mutedtext")
