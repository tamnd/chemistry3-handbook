"""F2, Chapter 12, fig:nbk-page-with-notes. The hour as it was written, with a crossed line, a surprise and the times. The main figure."""

from _f2_12 import ASK, OK, hand, page, said, strike

from chb.figlib import FULL, figure, tint

HIGH = 9.1
LINES = ["16:10  sand 20.0 g, salt 10.0 g, clips 2.0 g, in the bowl", "16:18  clips out with a magnet, still dry", "16:25  50 mL tap water, 40 °C, on the bowl, stirred",
         "16:31  cloudy, sand below, no salt to be seen", "16:34  through a coffee filter into a dish",
         "Not planned: fine sand in the dish! The filter has", "a fold that leaks. New filter, clean dish, 16:38",
         "16:44  rinse, 10 mL   15 mL, then one more, 15 mL", "16:52  dish and filter on the shelf, open, to dry",
         "Thu 16:  sand and filter 21.0 g, salt and dish 12.6 g", "Fri 17:  21.0 g and 12.6 g, so I call it dry",
         "empty:  filter 1.2 g, dish 3.0 g, clips 2.0 g", "sand 19.8 g, salt 9.6 g, all 31.4 g of 32.0 g",
         "I think the 0.6 g is salt in the wet sand, and", "some sand in the first filter. Next time: weigh both."]
NOTES = {0: ("the scale shows one digit", "after the point, so does she"), 2: ("how much, how warm, when",), 3: ("what she saw,", "not what it means"),
         5: ("the surprise has a place", "and a time"), 7: ("one line through it, and", "one can still read it"), 9: ("what the display showed,", "with the vessel"),
         13: ("what she thinks stands apart",)}


@figure("f2-12-page-with-notes", size=(FULL, HIGH / 2.54), kind="drawing",
        alt="A full page by hand, headed Tuesday 14 April 2026, page 23, with notes in the margin. " + " ".join(LINES).replace("10 mL   15 mL", "10 mL is struck out, 15 mL")
            + " The notes say: " + "; ".join(" ".join(v) for v in NOTES.values()) + ".")
def page_with_notes(c):
    c.view(0, 13.46, 0, HIGH)
    x1 = 8.85
    line = page(c, 0.05, 0.1, x1, HIGH - 0.05, step=0.53, first=0.42)
    c.polygon([(0.1, line(7) - 0.23), (x1 - 0.05, line(7) - 0.23), (x1 - 0.05, line(6) + 0.24), (0.1, line(6) + 0.24)], fill=tint(ASK, 0.86), color=None)
    hand(c, 0.3, line(0), "Tuesday 14 April 2026")
    hand(c, x1 - 0.25, line(0), "p. 23", pos="left")
    for i, s in enumerate(LINES):
        if "10 mL   15 mL" in s:
            hand(c, 0.3, line(i + 1), s.split("10 mL   ")[0])
            hand(c, 2.12, line(i + 1), "10 mL")
            strike(c, 2.05, 3.0, line(i + 1))
            hand(c, 3.12, line(i + 1), s.split("10 mL   ")[1])
        else:
            hand(c, 0.3, line(i + 1), s)
    for i, words in NOTES.items():
        y = line(i + 1)
        c.segment((x1 + 0.08, y), (x1 + 0.4, y), color=OK, width=0.9)
        for k, w in enumerate(words):
            said(c, x1 + 0.5, y - 0.38 * k, w, color=OK)
