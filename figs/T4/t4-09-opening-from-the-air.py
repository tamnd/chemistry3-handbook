"""T4, Chapter 9, fig:crk-opening-from-the-air. A real cracker from the air, and below it the way of the gas through a furnace."""

from _t4_09 import FULL, GREY, ROOT, STEAM, arrow, figure, page, says, tint, words

from chb.figlib import photo

H = 3.55


@figure("t4-09-opening-from-the-air", size=(FULL, H), kind="photograph",
        alt="A photograph from the air of a large chemical plant beside a river, with columns, pipes and a tall red and white flare with a flame. "
            "Beside it a drawing: a gas of about 600 degrees goes into a tube of about 20 metres in a furnace, leaves it at 840 to 860 degrees and "
            "goes into a cooler.")
def views(c):
    page(c, FULL, H)
    p = photo.show(c, photo.read(ROOT + "/photos/cracker-from-the-air"), 8.0, at=(0.2, 8.85), bar=False, credit=True)
    low = 8.85 - p.photo.height * p.k
    assert low > 3.0
    # the strip: a tube in a fire and a cooler
    x0, x1, y = 2.6, 8.2, 1.25
    c.rounded_rect(x0, 0.45, x1, 2.05, 0.12, fill=tint("#D9480F", 0.8), color="#8F5B00", width=1.1)
    for k in range(9):
        x = x0 + 0.45 + 0.59 * k
        c.path([(x - 0.12, 0.5), (x - 0.08, 0.78), (x, 0.98), (x + 0.08, 0.78), (x + 0.12, 0.5)], color="#B91C1C", width=0.9, fill=tint("#D9480F", 0.45), closed=True)
    c.rounded_rect(x0 - 0.45, y - 0.13, x1 + 0.45, y + 0.13, 0.05, fill=tint("#D9480F", 0.35), color="#7C2D12", width=1.0)
    words(c, (x0 + x1) / 2, 1.72, "a furnace, and a tube of about 20 m")
    arrow(c, [(1.35, y), (2.1, y)], "mass")
    words(c, 0.75, y, ["gas and", "steam,", "600 °C"])
    arrow(c, [(8.7, y), (9.5, y)], "mass")
    c.rounded_rect(9.55, 0.45, 11.0, 2.05, 0.12, fill=tint(STEAM, 0.75), color=STEAM, width=1.1)
    words(c, 10.28, y, ["the", "cooler"])
    arrow(c, [(11.05, y), (11.85, y)], "mass")
    words(c, 12.6, y, ["ethene", "and more"])
    words(c, 8.45, 2.35, "850 °C", pos="right", colour="#B91C1C")
    for k, t in enumerate((["In the furnace", "nearly 250 degrees", "hotter."], ["Out again before you", "can say one."], ["Then cooled", "at once."])):
        words(c, 8.75, 7.9 - 1.6 * k, t, pos="right")
    c.segment((8.5, low), (8.5, 8.8), color=GREY, width=0.6)
    says(c, 13.2, 3.15, "model of a plant")
