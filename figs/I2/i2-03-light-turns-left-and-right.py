"""I2, Chapter 3, fig:cis-light. Which way the two hands and their mixture turn the plane of light, without numbers."""

from _i2_03 import LEFT, RIGHTHAND, page, panel, polar, sweep, tint

from chb.figlib import FULL, figure


@figure("i2-03-light-turns-left-and-right", size=(FULL, 2.3), aspect="auto", kind="graph",
        alt="Three dials that show the direction of the light after the solution. For the left hand of the ion the line has turned with the clock, to the "
            "plus side. For the right hand it has turned by the same angle against the clock, to the minus side. For equal parts of both it "
            "stands upright as before.")
def light_turns_left_and_right(c):
    page(c, FULL, 2.3)
    for k, (word, sign, turn, hue) in enumerate((("Λ", "turns to plus", -38, LEFT), ("Δ", "turns to minus", 38, RIGHTHAND),
                                                 ("equal parts of both", "no turn", 0, "#475569"))):
        x = 2.3 + 4.43 * k
        panel(c, x - 2.12, 0.1, x + 2.12, 5.75)
        o = (x, 3.5)
        c.circle(o, 1.5, fill=tint(hue, 0.92), color="#94A3B8", width=1.0)
        c.segment(polar(o, 1.75, 90), polar(o, 1.75, 270), color="mutedtext", width=1.0, dash="dashed")
        c.arrow(polar(o, 1.35, 270 + turn), polar(o, 1.35, 90 + turn), color=hue, width=2.6, both=True)
        if turn:
            sweep(c, o, 1.78, 90 + (3 if turn > 0 else -3), 90 + turn, colour=hue, width=1.4)
        c.text((x, 1.05), rf"\strut\textbf{{{word}}}" if k < 2 else r"\strut " + word, gap=0, color=hue if k < 2 else "ink")
        c.text((x, 0.52), r"\strut " + sign, gap=0)
