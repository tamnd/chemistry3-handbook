"""S15, Chapter 8, fig:yld-dry-until-it-stands. Five weighings, and when to stop."""

from _s15 import MARK, STRUT, page, table

from chb.figlib import FULL, figure

T = (0, 2, 4, 6, 8)
MASS = [round(0.87 + 0.25 * 2.0 ** (-t), 2) for t in T]
assert MASS == [1.12, 0.93, 0.89, 0.87, 0.87]


@figure("s15-08-dry-until-it-stands", size=(FULL, 1.8), kind="drawing",
        alt="A table of five weighings. After 0 hours 1.12 g, 112 percent. After 2 hours 0.93 g, 0.19 g less, 93 percent. After 4 hours 0.89 g, 0.04 g less, 89 percent. After 6 hours 0.87 g, 0.02 g less, 87 percent. After 8 hours 0.87 g, nothing less, 87 percent: stop.")
def f(c):
    page(c, FULL, 1.8)
    rows = [[f"{t} hours", f"{m:.2f} g", "" if k == 0 else f"{MASS[k - 1] - m:.2f} g" if MASS[k - 1] > m else "nothing", rf"{100 * m:.0f} \%", ("wait", "wait", "wait", "wait", "stop")[k]]
            for k, (t, m) in enumerate(zip(T, MASS, strict=True))]
    table(c, 0.25, 4.4, (2.5, 2.4, 3.6, 2.4, 2.1), rows, heads=("after", "mass", "lost since the last time", "yield", "what to do"), high=0.7, head=0.7, colours=(None, None, None, MARK, MARK))
