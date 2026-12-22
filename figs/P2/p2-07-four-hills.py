"""P2, Chapter 7, fig:cat-four-hills. The four hills of the table beside RT at 25 °C, as bars."""

from _p2_07 import CATALASE_EA, IODIDE, IODIDE_EA, PEROXIDE, RED, ROOM, STEEL_EA, WATER_EA, YEAST, R

from chb.figlib import FULL, figure, tint

RT = R * ROOM
BARS = (("in the water", WATER_EA, PEROXIDE), ("on a steel wall", STEEL_EA, "#6B7280"), ("with iodide", IODIDE_EA, IODIDE),
        ("in catalase", CATALASE_EA, YEAST))
TIMES = [round(ea / RT) for _, ea, _ in BARS]
assert round(RT, 2) == 2.48 and TIMES == [85, 25, 23, 5]


@figure("p2-07-four-hills", size=(FULL, 1.75), kind="graph",
        alt="Four bars for the activation energies of the falling apart of peroxide: 210 kilojoules per mole in the water, 62 on a steel wall, "
            "56 with iodide and 13 in catalase. Below them a thin bar for RT, 2.5. The hills are 85, 25, 23 and 5 times as high as RT.")
def four_hills(c):
    for x in (0, 50, 100, 150, 200):
        c.segment((x / 20, 0.1), (x / 20, 4.6), color="light", width=0.8)
        c.text((x / 20, 0.1), str(x), pos="below", gap=4)
    c.text((11.1, 0.1), "kJ/mol", pos="below right", gap=4)
    for i, ((name, ea, colour), n) in enumerate(zip(BARS, TIMES, strict=True)):
        y = 4.0 - 0.85 * i
        c.path([(0, y), (ea / 20, y), (ea / 20, y + 0.5), (0, y + 0.5)], closed=True, color=colour, width=0.9, fill=tint(colour, 0.55))
        c.text((0, y + 0.25), name, pos="left", gap=6)
        c.text((ea / 20, y + 0.25), f"{ea:.0f}, or {n} times $RT$", pos="right", gap=6, color=colour)
    c.path([(0, 0.35), (RT / 20, 0.35), (RT / 20, 0.85), (0, 0.85)], closed=True, color=RED, width=0.9, fill=RED)
    c.text((0, 0.6), r"$RT$ at 25 °C", pos="left", gap=6)
    c.text((RT / 20, 0.6), f"{RT:.1f}", pos="right", gap=6, color=RED)
