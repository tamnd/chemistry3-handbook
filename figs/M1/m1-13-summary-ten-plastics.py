"""M1, Chapter 13, fig:hrd-summary-ten-plastics. Ten plastics with their two temperatures and what they are in a room."""

from _m1_13 import TEN, bag, minus, page

from chb.figlib import FULL, figure
from chb.figlib import table


ROOM_IS = {"polyethylene (bag)": "tough", "natural rubber (band)": "a rubber, with ties", "polypropylene (box)": "tough"}


def told(pair):
    if not pair:
        return "none"
    a, b = pair
    return minus(a) if a == b else f"{minus(a)} to {minus(b)}"


@figure("m1-13-summary-ten-plastics", size=(FULL, 3.2), kind="drawing",
        alt="A table of ten plastics. Polyethylene minus 100 and 132 degrees Celsius, tough. Natural rubber minus 72 and 6 to 16, a rubber. Polypropylene 0 and 160 to 166, tough. Nylon 6 47 and 215 to 218, PLA 60 to 65 and "
            "150 to 160, PET 70 and 248 to 250, all stiff. PVC 80, polystyrene 95, acrylic glass 105 and polycarbonate 145, without melting, all stiff.")
def ten(c):
    page(c, FULL, 3.2)
    for _name, glass, melt in TEN:
        assert (glass[0] > 20) == (_name not in ROOM_IS)
        assert not melt or (melt[1] < 20) == _name.startswith("natural")
    table.Table(c, [[n, told(g), told(m), ROOM_IS.get(n, "stiff")] for n, g, m in TEN], head=["plastic", "glass transition, °C", "melting, °C", "in a room of 20 °C"], widths=(4.35, 3.1, 2.5, 3.2),
                height=0.66, at=(0.2, 7.75), align=("left", "center", "center", "left"))
