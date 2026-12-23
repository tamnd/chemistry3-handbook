"""P4, Chapter 3, fig:hon-runs-of-signs. The signs of the residuals of note 1 and of note 3."""

from _p4_03 import BACK, FORWARD, FULL, NOTE1, NOTE3, T26, USED, page, tint

from chb.figlib import figure

ONE = NOTE1.r > 0
THREE = NOTE3.r > 0


def changes(s):
    return int(sum(a != b for a, b in zip(s, s[1:], strict=False)))


assert changes(ONE) == 2 and changes(THREE) == 8
assert "".join("+" if s else "-" for s in ONE) == "++++++---------+"


@figure("p4-03-runs-of-signs", size=(FULL, 1.75), kind="graph",
        alt="Two rows of sixteen boxes with a plus or a minus. Note 1: six plus, nine minus, one plus, so 2 changes. Note 3: plus and minus in "
            "short groups, with 8 changes.")
def signs(c):
    page(c, FULL, 1.75)
    w, x0 = 0.56, 2.45
    for i, t in enumerate(T26):
        if i in (0, 5, 10, 15):
            c.label((x0 + (i + 0.5) * w, 0.62), f"{t:.0f}", pos="center")
    c.text((0.1, 0.62), "minute", pos="right", gap=0, color="muted")
    c.text((x0 + 16 * w + 0.35, 4.05), "changes", pos="right", gap=0, color="muted")
    for name, s, y in (("note 1, line", ONE, 2.75), ("note 3, curve", THREE, 1.3)):
        c.text((0.1, y + 0.3), name, pos="right", gap=0)
        for i, up in enumerate(s):
            x, colour = x0 + i * w, USED if up else BACK
            c.path([(x, y), (x + w, y), (x + w, y + 0.62), (x, y + 0.62)], closed=True, width=0.5, color="muted", fill=tint(colour, 0.75))
            c.label((x + w / 2, y + 0.31), "+" if up else "-", pos="center", color=colour)
        for i in range(15):
            if s[i] != s[i + 1]:
                x = x0 + (i + 1) * w
                c.segment((x, y - 0.12), (x, y + 0.78), color=FORWARD, width=1.6)
        c.label((x0 + 16 * w + 0.95, y + 0.31), str(changes(s)), pos="center", color=FORWARD)
