"""F7, Chapter 9, fig:see-three-views. Sparkling water, carbon dioxide in its three patterns, and the sentence."""

from _f7 import page, tint
from _f7_08 import ball_and_stick, square
from _f7_09 import AGAINST, BEND, INFRARED, LINE, STICKS, TOGETHER

from chb.figlib import FULL, figure

BUBBLES = ((1.55, 1.5, 0.09), (2.0, 1.25, 0.06), (2.6, 1.7, 0.1), (1.8, 2.2, 0.11), (2.4, 2.6, 0.08), (2.9, 2.4, 0.06), (1.6, 3.0, 0.08), (2.15, 3.3, 0.12), (2.75, 3.5, 0.1),
           (1.75, 3.9, 0.12), (2.4, 4.1, 0.11), (2.9, 4.2, 0.09), (1.45, 4.3, 0.09))


@figure("f7-09-three-views-co2-bands", size=(FULL, 2.7), kind="three-views",
        alt="Three views of the gas in sparkling water. What you see: a glass of clear water with rising bubbles. What the particles do: one molecule of carbon dioxide three times, with arrows for both bonds longer, for one bond longer and the other one shorter, and for the bend. The last two are marked as seen in infrared light. What the symbols say: the integral is zero unless the product contains the row that no move changes.")
def views(c):
    page(c, FULL, 2.7)
    for x, words in ((2.2, "what you see"), (6.75, "what the particles do"), (11.3, "what the symbols say")):
        c.text((x, 6.45), words)
    c.path([(0.95, 4.6), (1.15, 0.9), (3.25, 0.9), (3.45, 4.6)], closed=True, color=None, fill=tint("#0EA5E9", 0.8))
    c.path([(0.9, 5.5), (1.15, 0.8), (3.25, 0.8), (3.5, 5.5)], color="ink", width=1.4)
    c.segment((0.95, 4.6), (3.45, 4.6), color="#0369A1", width=1.0)
    for x, y, r in BUBBLES:
        c.circle((x, y), r, color="#0369A1", fill="white", width=0.8)
    for k, (u, words) in enumerate(((TOGETHER, "no infrared band"), (AGAINST, "a band"), (BEND, "a band"))):
        y = (5.45, 3.75, 1.75)[k]
        ball_and_stick(c, (0, 0, 0.85, (6.75, y)), ["C", "O", "O"], LINE, STICKS, u, 0.62 if k < 1 else 0.42, size=0.9)
        c.text((6.75, y - 0.72), words, size="small", color=INFRARED if k else "mutedtext")
    square(c, (9.45, 1.75), (13.15, 5.2), color="light", fill=tint("#CBD5E1", 0.7))
    for k, words in enumerate(("The integral is zero", "unless the product", "contains the row", "that no move changes.")):
        c.text((11.3, 4.7 - 0.8 * k), words, size="small")
