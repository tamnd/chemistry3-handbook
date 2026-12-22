"""P1, Chapter 4, fig:nuc-x-ray-staircase. The two X-ray lines of ten elements, at the angles of moseley1913, Table I
(third order). Our own drawing of what his Plate XXIII shows; the width of a line stands for its strength."""

from _p1_04 import NEG, PLATE, under

from chb.figlib import BACK, WIDE, figure, tint

NAMES = ["Ca", "Sc", "Ti", "V", "Cr", "Mn", "Fe", "Co", "Ni", "Cu", "Zn"]


@figure("p1-04-x-ray-staircase", size=(WIDE, 2.9), aspect="auto", kind="spectrum",
        alt="Eleven strips of a photographic plate, one below the other, from calcium at the top to zinc at the bottom, over "
            "an axis of angles from 10 to 40 degrees. Each strip has one thick dark line and a thin one to its left. From "
            "strip to strip both lines move to smaller angles, like a staircase: calcium 36.7 and 33.3 degrees, titanium "
            "29.3 and 26.6, and so on to zinc, 14.85 and 13.4. The strip of scandium is empty.")
def staircase(c):
    c.view(5.5, 41, -13.6, 1.6)
    for i, name in enumerate(NAMES):
        y = -i
        c.rounded_rect(10, y - 0.42, 40, y + 0.42, 0.05, color="light", width=0.5, fill=tint("#6B7280", 0.9), layer=BACK)
        c.text((9.4, y), name, pos="left", gap=2)
        if name not in PLATE:
            c.text((25, y), "no plate", color="muted")
            continue
        _, strong, weak, _ = PLATE[name]
        c.segment((strong, y - 0.42), (strong, y + 0.42), color="ink", width=2.6)
        c.segment((weak, y - 0.42), (weak, y + 0.42), color="ink", width=0.9)
    c.text((PLATE["Ca"][1], 0.45), "strong", pos="above", gap=2)
    c.text((PLATE["Ca"][2], 0.45), "weak", pos="above", gap=2)
    c.segment((10, -11), (40, -11), color="ink", width=0.7)
    for a in (10, 20, 30, 40):
        c.segment((a, -11), (a, -11.25), color="ink", width=0.7)
        c.text((a, -11.25), f"{a}°", pos="below", gap=2)
    c.arrow((38.5, -7.0), (31, -7.0), color=NEG, width=0.9)
    c.text((34.7, -8.0), "shorter waves", color=NEG)
    under(c, 25, -11.25, "angle at which the crystal sends the line back", gap=13)
