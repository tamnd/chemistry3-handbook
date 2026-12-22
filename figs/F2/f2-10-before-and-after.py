"""F2, Chapter 10, fig:mel-before-after. The melting range of benzoic acid with 6, 2 and 0.5 % of strangers, by the simplest law. The shares are chosen."""

from _f2_04 import STEEL
from _f2_10 import BENZOIC, CINNAMIC, MELT, ZERO, ends_at, lowest, tint

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

SEEN = 0.2
ROUNDS = ((0.06, "as it came"), (0.02, "after one round"), (0.005, "after two rounds"))
LOW = lowest(BENZOIC, CINNAMIC)[1]
RANGES = [(max(LOW, ends_at(BENZOIC, min(0.9, x / SEEN))), ends_at(BENZOIC, x)) for x, _ in ROUNDS]
assert [(round(a), round(b, 1)) for a, b in RANGES] == [(98, 117.9), (115, 120.9), (121, 122.0)], RANGES


@figure("f2-10-before-and-after", size=(WIDE, 2.4), aspect="auto", kind="graph",
        alt="Three bars over a scale of temperature. As it came, with 6 percent of strangers, the range goes from 98 to 117.9 degrees Celsius. After one round, with 2 percent, from "
            "115 to 120.9. After two rounds, with half a percent, from 121 to 122.0. A dashed line marks the pure solid at 122.4 degrees.")
def before_after(c):
    f = ph.Frame(c, (94, 126), (0, 3.6))
    f.axes(r"\text{temperature / °C}", "", xticks=[95, 100, 105, 110, 115, 120, 125], yticks=[], over=(3, 0.2))
    c.segment(f(BENZOIC[0] - ZERO, 0), f(BENZOIC[0] - ZERO, 3.5), color=STEEL, width=0.9, dash="dashed")
    for k, ((lo, hi), (x, words)) in enumerate(zip(RANGES, ROUNDS, strict=True)):
        y = 2.65 - 1.05 * k
        c.path([tuple(f(lo, y)), tuple(f(hi, y)), tuple(f(hi, y + 0.45)), tuple(f(lo, y + 0.45))], closed=True, fill=tint(MELT, 0.45), color=MELT, width=0.9)
        c.text(f(lo, y + (0.22 if k else 0.44)), rf"{words}, {100 * x:g} \%", pos="left" if k else "above right", gap=4, size="small")
