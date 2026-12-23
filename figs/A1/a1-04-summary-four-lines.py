"""A1, Chapter 4, fig:spc-summary. The chapter in four small pictures: forms, shares, two accounts, one crossing."""

from _a1_04 import CIT, CITRIC, FILL, LINE, OXONIUM, RIM, SODIUM, STRUT, bar, form, mean_charge, page, shares, solve, surplus

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

CT, NA = 0.050, 0.020
AT = solve([(CITRIC, CT, 0)], NA)
H = 10 ** -AT
assert round(AT, 2) == 2.97 and abs(NA + H - CT * mean_charge(CITRIC, AT)) < 1e-9


@figure("a1-04-summary-four-lines", size=(FULL, 3.4), aspect="auto", kind="drawing",
        alt="Four fields. 1, forms: four dots with the digits 0 to 3 for the four forms of citric acid. 2, shares: a bar for pH 5 that is cut in 0.5, 35.5, 61.6 and 2.5 percent. "
            "3, two accounts: a bar of sodium and H3O+ as long as the bar of the charge on the acid. 4, one crossing: a falling line that meets zero once, at pH 2.97.")
def four(c):
    page(c, FULL, 3.4)
    for x, y, words in ((0.2, 8.15, "1. Which forms are there?"), (7.0, 8.15, "2. How much of each?"), (0.2, 3.95, "3. Do both accounts close?"), (7.0, 3.95, "4. At which pH?")):
        c.text((x, y), STRUT + words, pos="right")
    c.segment((6.65, 0.2), (6.65, 8.4), color="light", width=0.8)
    c.segment((0.1, 4.4), (13.3, 4.4), color="light", width=0.8)
    for k in range(4):
        x = 0.95 + 1.5 * k
        form(c, x, 6.75, k, 0.32)
        c.text((x, 5.95), STRUT + CIT[k], size="small")
        if k < 3:
            c.arrow((x + 0.45, 6.75), (x + 1.05, 6.75), color="muted", width=1.0, both=True)
            c.text((x + 0.75, 7.12), f"{CITRIC[k]:.2f}", color="mutedtext", size="small")
    parts = shares(CITRIC, 5)
    bar(c, 7.1, 13.2, 6.35, 0.75, parts)
    c.text((7.1 + 6.1 * (parts[0] + parts[1] / 2), 6.72), "36", color="ink")
    c.text((7.1 + 6.1 * (parts[0] + parts[1] + parts[2] / 2), 6.72), "62", color="white")
    c.text((10.15, 5.75), STRUT + "citric acid at pH 5, in percent", color="mutedtext", size="small")
    long, x0 = 5.6 / 0.022, 0.4
    for y, pieces in ((2.35, ((NA, SODIUM, r"$\mathrm{Na^+}$"), (H, OXONIUM, ""))), (1.2, ((NA + H, FILL[1], "minus on the acid"),))):
        x = x0
        for v, ink, words in pieces:
            c.polygon([(x, y), (x + long * v, y), (x + long * v, y + 0.7), (x, y + 0.7)], fill=ink, color=RIM, width=0.7)
            if words:
                c.text((x + long * v / 2, y + 0.35), STRUT + words, size="small")
            x += long * v
    c.text((x0, 0.7), STRUT + r"the short piece is $\mathrm{H_3O^+}$", pos="right", color="mutedtext", size="small")
    f = ph.Frame(c, (0, 7), (-0.10, 0.10), box=(7.4, 0.95, 13.0, 3.45))
    f.axes("", "", "", "", xticks=range(8), yticks=())
    c.segment(f(0, 0), f(7, 0), color="ink", width=1.0)
    lo = next(p / 1000 for p in range(7000) if surplus(p / 1000, [(CITRIC, CT, 0)], NA) < 0.1)
    f.curve(lambda p: surplus(p, [(CITRIC, CT, 0)], NA), lo, 6.0, color=LINE[2], width=2.3, n=200)
    c.circle(f(AT, 0), 0.12, n=24, fill="white", color="#B45309", width=1.7)
    c.text(f(AT + 0.35, 0.028), "2.97", color="#B45309", pos="right")
    c.text((10.2, 0.2), "pH", color="mutedtext", size="small")
