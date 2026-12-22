"""F2, Chapter 7, fig:cry-which-property. Magnet, water, paper and air: which part answers each of them."""

from _f2_07 import GOOD, STEEL, tint

from chb.figlib import FULL, figure


@figure("f2-07-which-property-parts-them", size=(FULL, 2.1), kind="map",
        alt="Four boxes in a row with an arrow from each to the next. Magnet: it takes the clips and leaves sand and salt. Water: it takes the salt and leaves the sand. "
            "Paper: it holds the sand and lets salt water through. Air: it takes the water and leaves the salt.")
def steps(c):
    c.view(0, 20.4, -0.6, 7.6)
    rows = {"magnet": ("takes: clips", "leaves: sand, salt"), "water": ("takes: salt", "leaves: sand"), "paper": ("stops: sand", "lets by: salt water"),
            "air": ("takes: water", "leaves: salt")}
    ask = {"magnet": ("Does a magnet", "pull it?"), "water": ("Does it", "dissolve?"), "paper": ("Is it larger", "than the holes?"), "air": ("Does it go", "into the air?")}
    for i, name in enumerate(rows):
        x = 5.2 * i + 0.1
        c.rounded_rect(x, 0, x + 4.5, 7, 0.25, fill=tint(STEEL, 0.92), width=0.9)
        c.text((x + 2.25, 6.25), f"{i + 1}. {name}", gap=0)
        c.segment((x + 0.4, 5.55), (x + 4.1, 5.55), color="muted", width=0.6)
        for k, words in enumerate(ask[name]):
            c.text((x + 2.25, 4.75 - 0.85 * k), words, gap=0, size="small")
        c.text((x + 2.25, 2.2), rows[name][0], gap=0, size="small", color=GOOD)
        c.text((x + 2.25, 1.1), rows[name][1], gap=0, size="small")
        if i < 3:
            c.arrow((x + 4.52, 3.4), (x + 5.18, 3.4), width=1.2)
