"""F4, Chapter 3, fig:sal-balance. The share of water in MgSO4 with 5 to 8 waters, beside the measured loss of mass of
Epsom salt, 51.4 with an uncertainty of 1.9 percent (Ruiz-Agudo and co-authors 2007)."""

from _f4_tags import COUNT, MARK, page, tint

from chb.figlib import WIDE, figure

SALT, WATER = 24.305 + 32.06 + 4 * 15.999, 2 * 1.008 + 15.999
LOSS, ERROR = 51.4, 1.9
SHARE = {n: 100 * n * WATER / (SALT + n * WATER) for n in (5, 6, 7, 8)}
assert [n for n, s in SHARE.items() if abs(s - LOSS) < ERROR] == [7]
assert [round(s, 1) for s in SHARE.values()] == [42.8, 47.3, 51.2, 54.5]


@figure("f4-03-hydrate-balance", size=(WIDE, 2.0), aspect="auto", kind="graph",
        alt="Points on a scale of loss of mass from 40 to 60 percent, for magnesium sulfate with five, six, seven and eight "
            "waters: 42.8, 47.3, 51.2 and 54.5 percent. A band marks the measured loss from 49.5 to 53.3 percent. Only "
            "the point for seven waters lies in the band.")
def hydrate_balance(c):
    page(c, WIDE, 2.0)
    u = lambda s: 2.4 + 0.4 * (s - 40)                                           # noqa: E731
    top, low = 4.25, 1.0
    c.polygon([(u(LOSS - ERROR), low), (u(LOSS + ERROR), low), (u(LOSS + ERROR), top), (u(LOSS - ERROR), top)],
              fill=tint(COUNT, 0.82), color=None)
    c.segment((u(LOSS), low), (u(LOSS), top), color=COUNT, width=1.2, dash="dashed")
    c.text((u(LOSS), top + 0.3), r"\strut measured", color=COUNT)
    for k, (n, s) in enumerate(SHARE.items()):
        y = 3.8 - 0.75 * k
        c.text((2.1, y), rf"\strut {n} waters", pos="left", gap=0)
        c.segment((u(40), y), (u(s), y), color=MARK, width=1.0)
        c.circle((u(s), y), 0.1, n=30, fill=MARK, color="ink", width=0.8)
        right = n != 7
        c.text((u(s) + 0.25, y) if right else (u(s) - 0.2, y + 0.27), rf"\strut {s:.1f}", pos="right" if right else "left", gap=0)
    c.segment((u(40), low), (u(60), low), width=1.0)
    for s in range(40, 61, 5):
        c.segment((u(s), low), (u(s), low - 0.1), width=1.0)
        c.label((u(s), low - 0.33), str(s), pos="center", size="footnotesize", tick=True)
    c.text((u(50), 0.22), r"loss of mass in \%")
