"""F3, Chapter 12, fig:awt-carbon-dioxide-interval. The intervals of one carbon atom, of two oxygen atoms, and of the whole molecule,
all drawn to the same scale."""

from _f3_12 import HEAVY, LIGHT, MEAN, ends, tint

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

C_, O_ = ends("C"), ends("O")
ROWS = (("C", C_, LIGHT, 4), ("2 O", tuple(2 * v for v in O_), HEAVY, 5), ("CO₂", tuple(a + 2 * b for a, b in zip(C_, O_, strict=True)), MEAN, 4))
assert [f"{v:.4f}" for v in ROWS[2][1]] == ["44.0077", "44.0111"]
assert f"{ROWS[1][1][1] - ROWS[1][1][0]:.5f}" == "0.00148"


@figure("f3-12-carbon-dioxide-interval", size=(WIDE, 1.8), aspect="auto", kind="graph",
        alt="Three bars to the same scale. The interval of carbon is 0.0020 wide, that of two oxygen atoms 0.0015, and that of "
            "carbon dioxide 0.0035, from 44.0077 to 44.0111. Its bar is as long as the two others together.")
def carbon_dioxide_interval(c):
    f = ph.Frame(c, (-0.0009, 0.0056), (0, 3.1))
    start = {"C": 0.0, "2 O": C_[1] - C_[0], "CO₂": 0.0}
    for k, (name, (a, b), colour, digits) in enumerate(ROWS):
        y, x = 2.6 - k, start[name]
        c.polygon([f(x, y - 0.25), f(x + b - a, y - 0.25), f(x + b - a, y + 0.25), f(x, y + 0.25)], fill=tint(colour, 0.6), color=colour, width=0.9)
        c.text(f(-0.00015, y), name, pos="left", gap=0, color=colour)
        c.text(f(0.0037, y), f"{a:.{digits}f} to {b:.{digits}f}", pos="right", gap=0, color=colour)
    for x in (0.0, C_[1] - C_[0], C_[1] - C_[0] + 2 * (O_[1] - O_[0])):
        c.path([f(x, 0.1), f(x, 3.0)], color="muted", width=0.5, dash="dashed")
