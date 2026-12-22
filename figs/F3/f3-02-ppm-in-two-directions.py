"""F3, Chapter 2, fig:usi-ppm-in-two-directions. Carbon dioxide and helium of the air, in parts per million by count and by mass."""

from _f3_02 import COUNT, GOOD, tint

from chb.figlib import FULL, figure

AIR = 28.97                                              # g/mol, the mean of dry air, and both parts per million: williams2024
GASES = (("carbon dioxide, 44.01 g/mol", 420, 44.01, "638", 650), ("helium, 4.003 g/mol", 5.24, 4.003, "0.72", 5.6))
for _, count, molar, printed, _ in GASES:
    assert f"{count * molar / AIR:.{0 if count > 100 else 2}f}" == printed


@figure("f3-02-ppm-in-two-directions", size=(FULL, 1.3), panels=2, cols=2, kind="drawing",
        alt="Two pairs of bars. For carbon dioxide the bar by count has 420 and the bar by mass is longer, 638. For helium the bar by count "
            "has 5.24 and the bar by mass is much shorter, 0.72.")
def ppm_in_two_directions(cs):
    for c, (name, count, molar, printed, top) in zip(cs, GASES, strict=True):
        for y, value, words, colour, what in ((0.95, count, f"{count}", COUNT, "by count"), (0, count * molar / AIR, printed, GOOD, "by mass")):
            x = 4.6 * value / top
            c.polygon([(0, y - 0.32), (x, y - 0.32), (x, y + 0.32), (0, y + 0.32)], color=colour, width=0.9, fill=tint(colour, 0.7))
            c.text((-0.15, y), what, pos="left", gap=0, color=colour)
            c.text((x + 0.15, y), words, pos="right", gap=0, color=colour)
        c.text((6.3, 0.5), " ", pos="center")
        c.caption = name
