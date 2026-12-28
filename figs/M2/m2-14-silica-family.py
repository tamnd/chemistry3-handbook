"""M2, Chapter 14, fig:flp-silica. The forms of silica: across, the changes that only turn; up and down, those that break bonds."""

from _m2_14 import BAD, COLD, FULL, GOOD, HOT, arrow, card, figure, page, say

ROWS = ((5.4, "cristobalite", "about 250 °C"), (3.3, "tridymite", "several small steps"), (1.2, "quartz", "573 °C"))


@figure("m2-14-silica-family", size=(FULL, 2.8), kind="drawing",
        alt="Six boxes in three rows. From below: quartz, tridymite, cristobalite, each with a cold form at the left and a hot form at the right. Double arrows across are marked turn, with 573 degrees "
            "for quartz and about 250 for cristobalite. Arrows between the hot forms are marked break, with 870 and 1470 degrees.")
def family(c):
    page(c, FULL, 2.8)
    for y, name, at in ROWS:
        for x, kind, ink in ((2.3, "cold", COLD), (8.0, "hot", HOT)):
            card(c, x - 1.45, y - 0.5, x + 1.45, y + 0.5, color=ink)
            say(c, x, y + 0.2, name, f"{kind} form")
        arrow(c, (3.95, y - 0.08), (6.35, y - 0.08), ink=GOOD, both=True)
        say(c, 5.15, y + 0.27, at, color=GOOD)
    for y, at in ((4.35, "1470 °C"), (2.25, "870 °C")):
        arrow(c, (8.0, y - 0.5), (8.0, y + 0.5), ink=BAD, both=True)
        say(c, 8.2, y, at, pos="right", color=BAD)
    say(c, 11.6, 5.6, "across: turn,", "fast, both ways", color=GOOD)
    say(c, 11.6, 3.5, "up and down:", "break, slow,", "often skipped", color=BAD)
    say(c, 5.15, 6.75, "one formula, six solids", color="mutedtext")
