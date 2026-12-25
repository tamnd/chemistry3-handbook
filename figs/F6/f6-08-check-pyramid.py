"""F6, Chapter 8, fig:smo-check-pyramid. The carbon atom on top of a pyramid with a square floor."""

from _f6_08 import FLOOR, PYRAMID, WIDE, canvas, figure, say, solid


@figure("f6-08-check-pyramid", size=(WIDE, 1.6), aspect="auto", kind="drawing",
        alt="A pyramid with a square floor. The carbon atom is at the top, and four neighbours without a name sit at the corners of the floor.")
def pyramid(c):
    canvas(c, WIDE, 1.6)
    solid(c, 3.0, 2.25, 1.55, [(u, v, w - 0.05) for u, v, w in PYRAMID], ("", "", "", ""), turn=22, tilt=24, r=0.24, edges=FLOOR, core_at=(0, 0, 0.55))
    say(c, 5.6, 3.1, "the carbon atom at the top", pos="right")
    say(c, 5.6, 0.95, ["four equal places", "on a square floor"], pos="right")
