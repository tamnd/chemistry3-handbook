"""P5, Chapter 13, fig:sky-bite-gone. The strips of three places as temperatures."""

from _p5_13 import BITE, FULL, Frame, base, figure, page, say, says, side, strips, thermometer

H = 2.6


@figure("p5-13-where-the-bite-turns-round", size=(FULL, H), kind="spectrum",
        alt="Three small graphs with one scale from 200 to 290 kelvin. Russia: the ground at 283 and a bite down to 226. Canada: the ground at 247 and a bite down to 209. Antarctica: all thirteen points lie between 206 and 210, there is no bite.")
def draw(c):
    page(c, FULL, H)
    for k, (place, name, ground, words) in enumerate((("land", "Russia", 283, "56 deep"), ("cold", "Canada", 247, "38 deep"), ("plateau", "Antarctica", 209, "no bite"))):
        x = 1.0 + 4.15 * k
        f = Frame(c, (500, 1350), (195, 292), (x, 0.95, x + 3.65, 5.3))
        rows = strips(place)
        c.segment(f(500, ground), f(1350, ground), color="muted", width=0.6, dash="dashed")
        thermometer(c, f, rows, r=0.06)
        low = min(r[3] for r in rows)
        say(c, *(f(790, low - 5 if k < 2 else 200.5)), words, color=BITE, size="small")
        base(c, f, "cm⁻¹", (600, 900, 1200), over=0.2)
        side(c, f, "", (200, 220, 240, 260, 280) if k == 0 else (), over=0.2)
        say(c, x + 0.1, 5.75, name)
        if k == 0:
            assert round(283 - low) in (56, 57)
    say(c, 0.2, 6.25, "temperature, K", size="footnotesize", color="mutedtext")
    says(c, 13.2, 6.25, "calculated from the strips, open: nothing measured")
