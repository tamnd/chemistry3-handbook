"""P4, Chapter 15, fig:clo-unknown. Still of the moving figure: question 3 with its table."""

from _p4_15 import FORMED, FULL, HIDDEN, NEW, OLD, USED, frame, lines, page, tint

from chb.figlib import figure


@figure("p4-15-unknown-reaction",
        size=(FULL, 2.6),
        aspect="auto",
        kind="drawing",
        alt="Question 3 of 6: what does each partner do? A bar chart of the constant for six runs. With 100 and 200 of B and no C: "
        "0.0200 and 0.0200 per second. With 100 of C and 100, 200 and 400 of B: 0.0067, 0.0100 and 0.0133. With 200 of C and "
        "100 of B: 0.0040. Without C, the partner B does nothing; C is a brake. The numbers are invented.")
def unknown_reaction(c):
    page(c, FULL, 2.6)
    c.text((0.2, 6.25), "question 3 of 6: what does each partner do?", pos="right", gap=0, color=HIDDEN)
    rows = ((100, 0, 0.0200), (200, 0, 0.0200), (100, 100, 0.0067), (200, 100, 0.0100), (400, 100, 0.0133), (100, 200, 0.0040))
    for b, q, k in rows:
        assert abs(0.02 * b / (b + 2 * q) - k) < 6e-5
    f = frame(c, (0, 6), (0, 0.022), (2.0, 1.55, 9.2, 5.2))
    f.axes("", "k'", "", "1/s", xticks=(), yticks=(0, 0.01, 0.02), over=0.2)
    for i, (b, q, k) in enumerate(rows):
        col = NEW if q == 0 else OLD
        c.path([f(i + 0.2, 0), f(i + 0.8, 0), f(i + 0.8, k), f(i + 0.2, k)], closed=True, color=col, width=0.8, fill=tint(col, 0.6))
        c.text(f(i + 0.5, 0) - (0, 0.35), str(b), pos="center", color=USED)
        c.text(f(i + 0.5, 0) - (0, 0.9), str(q), pos="center", color=FORMED)
    c.text((1.75, 1.2), "B", pos="left", gap=0, color=USED)
    c.text((1.75, 0.65), "C", pos="left", gap=0, color=FORMED)
    c.text((5.6, 0.2), "mmol/L at the start (invented)", pos="center", color="muted")
    lines(c, 10.0, 4.7, "No C: the", "partner B", "does nothing.", color=NEW, step=0.5)
    lines(c, 10.0, 2.9, "With C: slower,", "and B helps.", color=OLD, step=0.5)
