"""F3, Chapter 7, fig:rep-shake-the-inputs. One computation, and four more with one input changed by one in its last digit."""

from _f3_07 import MEAN, READ, tint

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph


def content(v=20.87, c=0.1000, m=60.05, p=2.00):
    """Grams of acetic acid in a litre of vinegar."""
    return v * c * m / p


ROWS = [("as measured", content()), ("titre 20.88 mL", content(v=20.88)), ("solution 0.1001 mol/L", content(c=0.1001)),
        ("molar mass 60.06 g/mol", content(m=60.06)), ("pipette 2.01 mL", content(p=2.01))]
SHOWN = [f"{x:.6f}" for _, x in ROWS]
assert SHOWN == ["62.662175", "62.692200", "62.724837", "62.672610", "62.350423"]


def same(a, b):
    """How many signs from the left are equal."""
    n = 0
    while n < len(a) and a[n] == b[n]:
        n += 1
    return n


assert [same(SHOWN[0], s) for s in SHOWN[1:]] == [4, 3, 4, 3]


@figure("f3-07-shake-the-inputs", size=(WIDE, 2.1), aspect="auto", kind="drawing",
        alt="Five lines with a number of eight digits each. The first is 62.662175. The titre changes it to 62.692200, the solution to "
            "62.724837, the molar mass to 62.672610 and the pipette to 62.350423. In the lines below the first, only 62 or 62.6 is dark, and "
            "the other digits are pale.")
def shake_the_inputs(c):
    f = ph.Frame(c, (0, 10), (0, 5))
    for i, ((words, _), s) in enumerate(zip(ROWS, SHOWN)):
        y = 4.5 - i
        c.text(f(0, y), words, pos="right", gap=0, color="ink")
        n = len(s) if i == 0 else same(SHOWN[0], s)
        for k, sign in enumerate(s):
            at = f(6.2 + 0.32 * k, y) if sign != "." else f(6.2 + 0.32 * k, y - 0.17)
            c.text(at, sign, gap=0, color=READ if k < n else tint(MEAN, 0.6), size="large")
    c.path([f(0, 4.0), f(9.0, 4.0)], color="ink", width=0.6)
