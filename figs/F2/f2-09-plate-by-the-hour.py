"""F2, Chapter 9, fig:tlc-plate-by-the-hour. Five plates of one flask, half an hour apart."""

from _f2_09_course import HIGH, LOW, TIMES, dark, share
from _f2_09_plate import page, plate

from chb.figlib import FULL, figure


@figure("f2-09-plate-by-the-hour", size=(FULL, 2.5), kind="apparatus",
        alt="Five plates at 0, 30, 60, 90 and 120 minutes, each with the lanes S and M. Lane S has the same dark spot each time. In lane M the upper spot fades and cannot be seen at 120 minutes, and a lower spot grows.")
def plate_by_the_hour(c):
    page(c, FULL, 2.5)
    k = 0.066
    for i, t in enumerate(TIMES):
        x = share(t)
        plate(c, (0.25 + 2.68 * i, 0.85), k, w=34, lanes=(10, 24), names=("S", "M"),
              spots=[(10, HIGH, 1.0), (24, HIGH, dark(x)), (24, LOW, dark(1 - x))])
        c.text((0.25 + 2.68 * i + 17 * k, 0.4), f"{t} min", gap=0)
