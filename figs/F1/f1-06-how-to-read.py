"""F1, Chapter 6, fig:var-how-to-read. The sign of a partial derivative, taken apart."""

from _f1_06 import HOLD_V, SLOPE_T, SURF

from chb.figlib import WIDE, figure


@figure("f1-06-how-to-read", size=(WIDE, 1.75), kind="drawing",
        alt="The partial derivative of p with respect to T at constant V, equal to 4.16 millibar per kelvin. Four notes point at its "
            "parts. The p above is the height that you read. The T below is the input that you move. The V behind the bracket is the "
            "input that you hold. The number has the unit of the height over the unit of the input.")
def how_to_read(c):
    c.label((0, 0), r"\left(\frac{\partial p}{\partial T}\right)_{\!V}", pos="center", size="LARGE", box=(1.9, 1.5))
    c.label((2.75, 0), rf"= {SLOPE_T:.2f}\ \mathrm{{mbar/K}}", pos="center", size="large")
    for tip, way, at, words, side, color in (
            ((-0.05, 0.62), (-0.7, 1.35), (-0.75, 1.45), "the height that you read", "left", "ink"),
            ((-0.05, -0.62), (-0.7, -1.35), (-0.75, -1.45), "the input that you move", "left", SURF),
            ((0.82, -0.52), (1.3, -1.35), (1.35, -1.45), "the input that you hold", "right", HOLD_V),
            ((3.6, 0.25), (3.2, 1.35), (1.15, 1.45), "height over input", "right", "ink")):
        c.segment(way, tip, color=color, width=0.8)
        c.text(at, words, pos=side, color=color, gap=0)
