"""P4, Chapter 6, fig:nev-lab-counts. Jug B before pouring for three shares, computed, with an invented run."""

from _p4_06 import FORMED, FULL, HIDDEN, USED, frame, page

from chb.figlib import figure


def course(share, turns=13, full=10):
    left, out = 0.0, []
    for i in range(turns):
        b = left + (100 if i < full else 0)
        out.append(b)
        left = b * (1 - share)
    return out


HALF, QUARTER, MOST = course(0.5), course(0.25), course(0.75)
assert [round(b) for b in HALF[:4]] == [100, 150, 175, 188] and round(QUARTER[9]) == 377 and round(MOST[9]) == 133
INVENTED = (100, 150, 180, 180, 200, 190, 200, 200, 190, 200, 100, 50, 30)
assert all(abs(a - b) <= 10 for a, b in zip(INVENTED, HALF, strict=True))


@figure("p4-06-lab-counts-of-jugs", size=(FULL, 2.8), kind="graph",
        alt="Millilitres in jug B before pouring against the turn from 1 to 13. With a share of three quarters the line stops at 133, with a half at 200, with a quarter it climbs to 377 at "
            "turn 10. After turn 10 no water comes and all three fall. Open rings of an invented run lie within 10 millilitres of the middle line.")
def counts(c):
    page(c, FULL, 2.8)
    f = frame(c, (0, 13), (0, 400), (1.2, 0.9, 11.6, 6.2))
    f.axes("\\text{turn}", "\\text{jug B before pouring}", "", "mL", xticks=range(1, 14), yticks=(0, 100, 200, 300, 400), over=0.3)
    c.helper(f(10.5, 0), f(10.5, 400))
    c.text(f(10.6, 392), "no water from A", pos="right", gap=0, color="muted")
    for data, col, dash in ((QUARTER, USED, "dashed"), (HALF, HIDDEN, "solid"), (MOST, FORMED, "dotted")):
        c.path([f(i + 1, b) for i, b in enumerate(data)], color=col, width=1.3, dash=dash)
    for i, b in enumerate(INVENTED):
        c.point(f(i + 1, b), color=HIDDEN, hollow=True, r=2.2)
    c.text(f(5, QUARTER[4]), "a quarter", pos="above left", gap=4, color=USED)
    c.text(f(6.5, 205), "a half (rings: invented)", pos="above", gap=4, color=HIDDEN)
    c.text(f(6.5, 128), "three quarters", pos="below", gap=4, color=FORMED)
