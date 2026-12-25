"""A3, Chapter 6, fig:flm-summary. The three hot places: what each is good for, and what to ask."""

from _a3 import page
from _a3_06 import GLOW, STEEL, burner, flame, grid

from chb.figlib import FULL, figure

H = 3.1


@figure("a3-06-summary-flame-furnace-plasma", size=(FULL, H), kind="drawing",
        alt="A table with three columns, each with a small picture. The flame is good for one metal in many waters; ask whether a compound does not break. The furnace is good for a drop with little metal in it; ask whether the repeats agree. "
            "The plasma is good for many metals at once; ask whether a second line agrees.")
def three(c):
    page(c, FULL, H)
    w = (2.1, 3.7, 3.7, 3.6)
    burner(c, 4.0, 6.35, 0.4, 0.3)
    flame(c, 4.0, 6.35, 0.6, 1.2)
    c.rounded_rect(6.9, 6.4, 8.6, 7.1, 0.1, fill="#F97316", color=STEEL, width=1.4)
    c.polygon([(7.62, 7.0), (7.88, 7.0), (7.88, 7.2), (7.62, 7.2)], fill="white", color=STEEL, width=1.0)
    for r in (-0.45, 0.45):
        c.segment((11.4 + r, 5.95), (11.4 + r, 6.75), color=STEEL, width=1.6)
        for y in (6.3, 6.55):
            c.circle((11.4 + 1.5 * r, y), 0.09, n=20, fill="#B45309", color="#B45309")
    c.path([(11.1, 6.3), (11.0, 6.7), (11.15, 7.1), (11.4, 7.6), (11.65, 7.1), (11.8, 6.7), (11.7, 6.3), (11.1, 6.3)], closed=True, smooth=True, fill="#F0ABFC", color="#86198F", width=1.0)
    grid(c, 0.2, 5.7, w, [("", "flame and lamp", "furnace and lamp", "plasma"),
                          ("good for", ["one metal", "in many waters"], ["a drop with", "little metal in it"], ["many metals", "in one run"]),
                          ("it reads", "what is absorbed", "what is absorbed", "what glows"),
                          ("ask first", ["does a compound", "stay whole?"], ["do the repeats", "agree?"], ["does a second", "line agree?"])],
         h=0.85, inks={1: GLOW, 2: STEEL, 3: "#86198F"})
