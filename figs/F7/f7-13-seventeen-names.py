"""F7, Chapter 13, fig:wlp-names. The 17 names by their largest turn, with the older short names."""

from _f7_13 import GROUPS, TURN, mark, page

from chb.figlib import FULL, figure


@figure("f7-13-seventeen-names", size=(FULL, 2.35), kind="drawing",
        alt="A table with five columns for the largest turns 1, 2, 3, 4 and 6. They hold 4, 5, 3, 3 and 2 names. Beside each name stands the older short name if it is a different one.")
def f(c):
    page(c, FULL, 2.35)
    many = []
    for k, n in enumerate((1, 2, 3, 4, 6)):
        x = 1.45 + 2.66 * k
        names = [(g, r["old_name"]) for g, r in GROUPS.items() if int(r["largest_turn"]) == n]
        many.append(len(names))
        c.rounded_rect(x - 1.25, 0.15, x + 1.25, 5.75, 0.12, color="light", fill="#F8FAFC", width=0.9)
        if n > 1:
            mark(c, (x - 0.4, 5.25), n, r=0.17)
        c.text((x + (0.25 if n > 1 else 0.0), 5.25), str(n))
        c.segment((x - 1.1, 4.85), (x + 1.1, 4.85), color="light", width=0.9)
        for i, (g, old) in enumerate(names):
            y = 4.35 - 0.68 * i
            c.text((x - (0.5 if old != g else 0.0), y), g, color=TURN)
            if old != g:
                c.text((x + 0.62, y), old, size="small", color="mutedtext")
        c.text((x, 0.5), f"{len(names)} names", size="small")
    assert many == [4, 5, 3, 3, 2]
