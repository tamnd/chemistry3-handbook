"""F7, Chapter 14, fig:flx-distance. The twenty forms in columns by their distance from 12+."""

from _f7_14 import FAR, FORMS, STEPS, TURN, name, page

from chb.figlib import FULL, figure


def columns():
    """The forms of each column, in an order with few crossings."""
    out = [["12+"]]
    for d in range(1, 6):
        def mean(f, before=out[-1]):
            got = [before.index(STEPS[f, k]) for k in range(1, 6) if STEPS.get((f, k)) in before]
            return sum(got) / len(got)
        out.append(sorted((f for f in FORMS if FAR[f] == d), key=lambda f: (mean(f), f)))
    return out


@figure("f7-14-forms-by-distance", size=(FULL, 3.0), kind="drawing",
        alt="Six columns of dots with lines between neighbouring columns. The columns hold 1, 3, 6, 6, 3 and 1 forms at the distances 0, 1, 2, 3, 4 and 5 steps. The first dot is 12 plus, and the last one is 12 minus.")
def far(c):
    page(c, FULL, 3.0)
    cols = columns()
    assert [len(col) for col in cols] == [1, 3, 6, 6, 3, 1]
    at = {f: (1.45 + 2.14 * d, 4.35 + 0.86 * ((len(col) - 1) / 2 - k) * (1.5 if len(col) == 3 else 1)) for d, col in enumerate(cols) for k, f in enumerate(col)}
    for (f, _), g in STEPS.items():
        if FAR[f] < FAR[g]:
            c.segment(at[f], at[g], color="muted", width=0.9)
        assert abs(FAR[f] - FAR[g]) == 1
    for f, p in at.items():
        c.circle(p, 0.21, color="ink", fill="#F6C98A" if f[:2] == "12" else "#A9C0F2", width=0.9)
    for d, col in enumerate(cols):
        c.text((1.45 + 2.14 * d, 1.55), str(len(col)), color=TURN)
        c.text((1.45 + 2.14 * d, 0.55), str(d), size="small")
    c.text((1.45, 4.85), name("12+"), size="small")
    c.text((12.15, 4.85), name("12-"), size="small")
    c.text((0.1, 2.05), "how many forms", size="small", pos="right", gap=0, color=TURN)
    c.text((0.1, 1.02), "how many steps", size="small", pos="right", gap=0, color="mutedtext")
