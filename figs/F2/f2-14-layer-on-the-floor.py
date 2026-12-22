"""F2, Chapter 14, fig:emg-layer. The layer of just burnable air on 20 m2 of floor for 10 mL and for 1 L of acetone, to scale beside a person of 1.7 m."""

from _f2_14 import CLOTH, HOT, SPILL, person, words

from chb.figlib import FULL, figure

RHO, MM, VM, LIMIT, AREA = 0.784, 58.08, 24.5, 0.025, 20.0      # g/mL, g/mol, L/mol, share, m2
GAS = 10 * RHO / MM * VM                                         # litres of vapour from 10 mL
SMALL = GAS / LIMIT / 1000 / AREA                                # metres
LARGE = 100 * SMALL
assert abs(GAS - 3.3) < 0.02 and abs(SMALL - 0.0066) < 0.0001 and abs(LARGE - 0.66) < 0.01
M = 1.2
assert abs(5 * 4 - AREA) < 1e-9


@figure("f2-14-layer-on-the-floor", size=(FULL, 1.75), kind="drawing",
        alt="Two rooms from the side, each 5 metres long and 3 metres high, with a person of 1.7 metres in it. In the left one 10 millilitres of acetone have evaporated, and the coloured layer on the floor is as thin as a line, 7 millimetres. In the right one it was one litre, and the layer reaches to 66 centimetres, above the knee of the person.")
def layer(c):
    c.view(0, 13.4, 0, 4.42)
    f = 0.62
    for x, h, name, high in ((0.15, SMALL, "10 mL of acetone", "7 mm"), (7.25, LARGE, "1 L of acetone", "66 cm")):
        c.polygon([(x, f), (x + 5 * M, f), (x + 5 * M, f + 3 * M), (x, f + 3 * M)], fill="white", width=1.3)
        person(c, x + 3.4, f, 1.7 * M, cloth=CLOTH[0], arms=[[(-0.12, 0.7), (-0.17, 0.56), (-0.14, 0.44)], [(0.12, 0.7), (0.17, 0.56), (0.14, 0.44)]])
        c.polygon([(x + 0.02, f), (x + 5 * M - 0.02, f), (x + 5 * M - 0.02, f + max(h * M, 0.03)), (x + 0.02, f + max(h * M, 0.03))], fill=SPILL, color=None, opacity=0.5)
        c.segment((x, f + max(h * M, 0.03)), (x + 5 * M, f + max(h * M, 0.03)), color=HOT, width=0.9)
        words(c, x + 2.5 * M, 0.28, name)
        c.text((x + 0.35, f + h * M + 0.3), r"\strut " + high, pos="right", gap=0, color=HOT)
        c.text((x + 0.2, f + 3 * M - 0.3), r"\strut 3\,m high, 5\,m long", pos="right", gap=0, size="scriptsize", color="mutedtext")


