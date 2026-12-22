"""F3, Chapter 9, fig:fit-opening. Five gas cylinders with a known fraction, and one with only a reading."""

from _f3_09 import CYL, FRACTION, LINE, ORDER, RATIO, READ, near, tint

from chb.figlib import FULL, figure

STEP, W, H = 2.3, 1.15, 2.7
# The unknown cylinder stands where the instrument puts it, between the second and the third standard.
SHOWN = [*ORDER[:2], None, *ORDER[2:]]
assert RATIO[ORDER[1]] < CYL < RATIO[ORDER[2]] and near(CYL, 0.9918, 4)


def gas_cylinder(c, x, fill, name):
    c.path([(x - 0.13, H), (x - 0.13, H + 0.42), (x + 0.13, H + 0.42), (x + 0.13, H)], width=0.8, closed=True,
           fill=tint("ink", 0.8))
    c.segment((x - 0.34, H + 0.5), (x + 0.34, H + 0.5), width=2.0)
    c.segment((x, H + 0.42), (x, H + 0.5), width=1.0)
    c.path([(x - W / 2, 0), (x - W / 2, H - 0.35), (x - 0.4, H - 0.08), (x - 0.15, H), (x + 0.15, H), (x + 0.4, H - 0.08),
            (x + W / 2, H - 0.35), (x + W / 2, 0)], width=0.9, closed=True, fill=fill)
    c.text((x, 1.95), name, pos="center", size="footnotesize")


@figure("f3-09-opening", size=(FULL, 2.3), kind="drawing",
        alt="Six gas cylinders in a row. Below each stands the reading of the instrument: 0.7965, 0.8953, 0.9918, 1.0047, "
            "1.1045 and 1.2060. Five have their fraction of sulfur dioxide on a label: 39.862, 44.685, 50.184, 55.120 "
            "and 60.139 micromoles in a mole. The third, C05 with the reading 0.9918, has a question mark.")
def opening(c):
    for i, k in enumerate(SHOWN):
        x = i * STEP
        gas_cylinder(c, x, "white" if k is None else tint(READ, 0.62), k or "C05")
        c.rounded_rect(x - 0.5, 0.75, x + 0.5, 1.4, 0.06, width=0.6, fill="white")
        c.label((x, 1.075), f"{FRACTION[k]:.3f}" if k else "?", pos="center", size="footnotesize" if k else "",
                color="ink" if k else LINE)
        c.rounded_rect(x - 0.62, -1.35, x + 0.62, -0.75, 0.08, width=0.8, fill=tint("ink", 0.93))
        c.label((x, -1.05), f"{RATIO[k] if k else CYL:.4f}", pos="center", color="ink" if k else LINE)
        c.arrow((x, -0.12), (x, -0.68), color="muted", width=0.7)
    c.text((-0.95, 1.075), "known", pos="left", gap=0)
    c.text((-0.95, -1.05), "read", pos="left", gap=0)
