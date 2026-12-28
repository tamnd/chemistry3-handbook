"""M2, Chapter 14, fig:flp-quartz-turns. Quartz seen along its main axis at three temperatures, from the records of the data set quartz-cells."""

from _m2_14 import (
    COLD,
    FULL,
    HOT,
    data,
    figure,
    page,
    quartz,
    records,
    say,
    slabs,
    tetrahedra,
)

TILT = {round(r["kelvin"]): data.tilt(row) for r, row in zip(records(), data.rows(), strict=True)}
assert [round(TILT[k], 1) for k in (298, 813, 838, 848)] == [16.2, 10.4, 8.4, 0.0]


@figure("m2-14-quartz-turns", size=(FULL, 2.6), kind="crystal",
        alt="Three pieces of quartz seen along the main axis, at 25, 565 and 575 degrees Celsius. Rings of six tetrahedra. In the cold the tetrahedra lean by 16 degrees, just below the change by 8, "
            "and above it they stand straight.")
def turns(c):
    page(c, FULL, 2.6)
    for x, t, name, ink in ((2.2, 298, "25 °C", COLD), (6.73, 838, "565 °C", COLD), (11.26, 848, "575 °C", HOT)):
        q = quartz(t)
        middle = (q["a"] * 0, q["a"] * 0)
        slabs(c, tetrahedra(q, reach=5.4, middle=middle), (x, 3.45), 0.28, ink, middle=middle)
        say(c, x, 6.3, name, color=ink)
        say(c, x, 0.75, f"turned by {TILT[t]:.0f}°" if t != 848 else "not turned")
