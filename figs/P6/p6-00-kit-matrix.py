"""P6, The kit, fig:p6-kit-matrix. Which home lab uses which thing."""

from _p6 import STRUT
from _p6_00 import materials

from chb.figlib import FULL, figure, tint

STUFF = materials()
PLAIN = {"water"}
ROWS = [("squared paper", ("paper",), "1 to 7 sheets"), ("paper bag or envelope", ("paper-bag",), "1"), ("coin", ("coin",), "1"), ("die", ("dice",), "1"),
        ("beads of one size", ("beads",), "200"), ("flat tray with an edge", ("tray",), "1"), ("table salt, new packet", ("salt",), "175 g"), ("pocket scale", ("pocket-scale",), "1"),
        ("thermometer, no mercury", ("thermometer",), "1"), ("cloth", ("cloth",), "1"), ("safety glasses", ("glasses",), "1 pair"), ("plastic cups", ("cups",), "2"),
        ("box with a tight lid", ("box",), "1")]
BESIDE = {"glasses", "cups", "box"}                  # named in the text of the salt lab, not in its material line
SHOWN = {name for _, names, _ in ROWS for name in names}
assert (SHOWN - BESIDE) | PLAIN == set(STUFF), (SHOWN | PLAIN) ^ set(STUFF)
STUFF.update({name: {8} for name in BESIDE})
assert STUFF["paper"] == {1, 2, 3, 4, 7, 9, 10, 11, 12, 13} and STUFF["paper-bag"] == {1, 2} and STUFF["coin"] == {9, 12} and STUFF["dice"] == {13}
assert STUFF["beads"] == STUFF["tray"] == {11} and STUFF["salt"] == STUFF["pocket-scale"] == STUFF["thermometer"] == {8} and STUFF["cloth"] == {8, 11}
assert set().union(*STUFF.values()) == set(range(1, 15)) - {5, 6, 14}
DX, DY = 0.48, 0.46


@figure("p6-00-kit-matrix", size=(FULL, 2.81), aspect="auto", kind="map",
        alt="A table of dots with thirteen rows of things against the fourteen chapters. Paper serves in ten chapters: 1, 2, 3, 4, 7 and 9 to 13. A paper bag serves in 1 and 2, a coin in 9 and 12, a die in 13, beads and a flat tray in 11, "
            "a cloth in 8 and 11. Salt, a pocket scale, a thermometer, safety glasses, two cups and a box with a lid serve in 8. Chapters 5, 6 and 14 need nothing.")
def matrix(c):
    for ch in range(1, 15):
        c.text((ch * DX, 0.08), STRUT + str(ch), size="small")
    c.text((7.5 * DX, 0.52), "chapter", size="small", color="muted")
    c.text((15 * DX, 0.08), STRUT + "how much", pos="right", size="small", color="muted", gap=0)
    for i, (name, names, much) in enumerate(ROWS):
        y, used = -(i + 0.7) * DY, set().union(*(STUFF[n] for n in names))
        if i % 2 == 0:
            c.polygon([(-4.5, y - DY / 2), (9.6, y - DY / 2), (9.6, y + DY / 2), (-4.5, y + DY / 2)], fill=tint("accent", 0.93), color=None)
        c.text((0.1, y), STRUT + name, pos="left", size="small", gap=0)
        c.text((15 * DX, y), STRUT + much, pos="right", size="small", gap=0)
        for ch in range(1, 15):
            c.point((ch * DX, y), color="accent" if ch in used else "light", r=2.0 if ch in used else 0.8)
    c.view(-4.6, 9.7, -(len(ROWS) + 0.3) * DY, 0.78)
