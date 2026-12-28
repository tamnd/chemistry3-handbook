"""Q2, Chapter 9, fig:spr-motion. The box of the first run at 0, 0.5 and 10 ps. The still picture of the moving one."""

from _q2_09 import FULL, argon, box_in_space, page, places, words

from chb.figlib import figure


@figure("q2-09-box-in-motion", size=(FULL, 2.5), kind="particles",
        alt="Three boxes with the 108 balls of the first run. At 0 picosecond they stand in rows. At 0.5 picosecond the rows are blurred. "
            "At 10 picoseconds no row can be seen.")
def fig(c):
    page(c, FULL, 2.5)
    first = {r["time_ps"]: r for r in argon("first-run")}
    for i, t in enumerate((0, 0.5, 10)):
        x, y = 2.3 + 4.55 * i, 3.6
        box_in_space(c, places("first", t), (x, y), 1.5)
        words(c, x, 0.45, f"{t} ps, {first[t]['temperature_K']:.0f} K")
