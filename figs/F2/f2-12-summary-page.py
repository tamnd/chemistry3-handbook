"""F2, Chapter 12, fig:nbk-summary-map. Plan, do, see, write, claim, and the page that all of them meet on."""

from _f2_12 import ASK, INK, OK, PAPER, hand, said, title

from chb.figlib import FULL, figure, tint

HIGH = 6.3
STEPS = [("Plan", ["date, aim,", "plan, risk"]), ("Do", ["step, amount,", "time, tool"]), ("See", ["what a camera", "would catch"]),
         ("Write", ["at once; raw;", "strike, not erase"]), ("Claim", ["sum, report,", "procedure"])]
W, GAP = 2.3, 0.49


@figure("f2-12-summary-page", size=(FULL, HIGH / 2.54), kind="map",
        alt="Five boxes in a row with arrows from one to the next. " + " ".join(f"{a}: {' '.join(b)}." for a, b in STEPS) + " Above, an arrow goes from claim back to plan: what next? "
            "Below lies the page, and each box is joined to it. From claim an arrow goes down to the page: how do you know? On the right sits the test: can a stranger repeat it without a question?")
def summary(c):
    c.view(0, 13.46, 0, HIGH)
    y0, y1 = 3.2, 4.85
    mid = []
    for i, (name, lines) in enumerate(STEPS):
        x = 0.02 + (W + GAP) * i
        mid.append(x + W / 2)
        c.rounded_rect(x, y0, x + W, y1, 0.12, fill=tint(OK, 0.88), color=OK, width=1.1)
        title(c, x + W / 2, y1 - 0.32, name, size="small")
        for k, s in enumerate(lines):
            said(c, x + W / 2, y1 - 0.83 - 0.43 * k, s, pos="center")
        if i < 4:
            c.arrow((x + W + 0.04, (y0 + y1) / 2), (x + W + GAP - 0.04, (y0 + y1) / 2), width=1.4)
    c.path([(mid[4], y1 + 0.05), (mid[4], 5.55), (mid[0], 5.55), (mid[0], y1 + 0.05)], color=ASK, width=1.3, arrow="->")
    said(c, (mid[0] + mid[4]) / 2, 5.85, "What next?", color=ASK, pos="center")
    # the page
    c.polygon([(0.1, 0.1), (13.35, 0.1), (13.35, 2.15), (0.1, 2.15)], fill=PAPER, width=0.9)
    c.segment((6.73, 0.1), (6.73, 2.15), width=0.8)
    for m in mid[:4]:
        c.arrow((m, y0 - 0.04), (m, 2.2), color=INK, width=1.1)
    c.arrow((mid[4], y0 - 0.04), (mid[4], 2.2), color=ASK, width=1.3)
    said(c, mid[4] - 0.15, 2.9, "How do", color=ASK, pos="left")
    said(c, mid[4] - 0.15, 2.5, "you know?", color=ASK, pos="left")
    title(c, 0.35, 1.72, "The page", pos="right")
    hand(c, 0.35, 1.18, "dish + salt 12.6 g,  dish 3.0 g")
    hand(c, 0.35, 0.65, "16:34 the filter leaks. Not planned.")
    title(c, 7.0, 1.72, "The test", pos="right")
    said(c, 7.0, 1.18, "Can a stranger repeat the work")
    said(c, 7.0, 0.65, "without a question?")
