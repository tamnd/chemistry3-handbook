"""F2, Chapter 12, fig:nbk-page-to-claim. From a sentence back to the scale, one step at a time."""

from _f2_12 import ASK, FOUND, INK, OK, PAPER, SALT, STEEL, TOTAL, display, hand, said, title

from chb.figlib import FULL, figure, tint

HIGH = 5.2
assert f"{100 * FOUND / TOTAL:.0f}" == "98"
STEPS = [("claim", "98 % came back"), ("table", "31.4 g of 32.0 g"), ("page", "p. 23, Fri 17 April"), ("display", ""), ("tool", "scale 2, steps of 0.1 g")]
ASKS = ["98 % of what?", "Where are the lines?", "What did it show?", "Which scale?"]


@figure("f2-12-page-to-claim", size=(FULL, HIGH / 2.54), kind="map",
        alt="Five boxes go down like stairs from left to right. Claim: 98 percent came back. Table: 31.4 of 32.0 g. Page: page 23, Friday 17 April. Display: 12.6 g. Tool: scale 2, steps of 0.1 g. "
            "At each step down stands a question: " + " ".join(ASKS))
def page_to_claim(c):
    c.view(0, 13.46, 0, HIGH)
    for i, (name, s) in enumerate(STEPS):
        x, y = 0.1 + 2.2 * i, HIGH - 0.95 - 1.03 * i
        c.rounded_rect(x, y, x + 4.45, y + 0.8, 0.1, fill=PAPER if i == 2 else tint(OK if i < 2 else STEEL, 0.88), color=OK if i < 2 else INK if i == 2 else STEEL, width=1.1)
        title(c, x + 0.15, y + 0.4, name, pos="right")
        if name == "display":
            display(c, x + 3.05, y + 0.4, f"{SALT[0]} g", w=1.7, h=0.44, size="footnotesize")
        elif i == 2:
            hand(c, x + 1.15, y + 0.4, s)
        else:
            said(c, x + 1.15, y + 0.4, s)
        if i < 4:
            c.arrow((x + 1.0, y - 0.02), (x + 2.15, y - 0.62), color=ASK, width=1.3)
            said(c, x + 4.75, y + 0.4, ASKS[i], color=ASK)
