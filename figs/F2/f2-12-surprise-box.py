"""F2, Chapter 12, fig:nbk-surprise. The place for what nobody planned."""

from _f2_12 import ASK, hand, page, said, title

from chb.figlib import WIDE, figure, tint

HIGH = 4.1
ROWS = [("What was different?", "fine sand in the dish"), ("When did I see it?", "16:36, two minutes after I poured"), ("What had I done last?", "a new coffee filter, folded twice"),
        ("What did I do then?", "new filter, clean dish, 16:38"), ("What do I think?", "the fold has a hole at the tip")]


@figure("f2-12-surprise-box", size=(WIDE, HIGH / 2.54), kind="drawing",
        alt="A box on a page with the title: this was not planned. " + " ".join(f"{a} {b}." for a, b in ROWS))
def surprise(c):
    c.view(0, 10.8, 0, HIGH)
    page(c, 0.05, 0.12, 10.7, HIGH - 0.05, step=99)
    c.rounded_rect(0.35, 0.35, 10.4, HIGH - 0.3, 0.12, fill=tint(ASK, 0.92), color=ASK, width=1.2)
    title(c, 0.65, HIGH - 0.65, "This was not planned", color=ASK, pos="right", size="small")
    for i, (a, b) in enumerate(ROWS):
        y = HIGH - 1.2 - 0.52 * i
        said(c, 0.65, y, a)
        hand(c, 4.5, y, b)
