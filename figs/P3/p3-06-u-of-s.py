"""P3, Chapter 6, fig:gib-u-of-s. The energy of one mole of argon in a rigid flask against its entropy, with one tangent."""

from _p3_06 import BIG, ENTROPY, GREY, HEAT, argon, argon_u, dot, page, ph, say

from chb.figlib import FULL, figure

H = 2.9
U3, S3, _ = argon(300)
assert abs((argon_u(S3 + 1e-4) - argon_u(S3 - 1e-4)) / 2e-4 - 300) < 1e-3         # the slope is the temperature


@figure("p3-06-u-of-s", size=(FULL, H), kind="graph",
        alt="The energy in kilojoules against the entropy in joules per kelvin. The curve starts at 1.2 for 100 kelvin and bends upward to 6.2 at 20 for 500 kelvin. At 300 kelvin a tangent touches "
            "it. A triangle on the tangent has a base of 4 joules per kelvin and a height of 1200 joules.")
def steep_is_hot(c):
    page(c, FULL, H)
    f = ph.Frame(c, (0, 22), (0, 7), box=(1.0, 0.85, 9.0, 6.6))
    f.axes("S", "U", "J/K", "kJ", xticks=(0, 5, 10, 15, 20), yticks=(0, 2, 4, 6), over=0.25, grid=False)
    f.curve(lambda s: argon_u(s) / 1000, 0, argon(515)[1], color="ink")
    line = lambda s: (U3 + 300 * (s - S3)) / 1000
    f.curve(line, 6.5, 21.5, color=HEAT)
    for t in (100, 200, 400, 500):
        u, s, _ = argon(t)
        dot(c, f(s, u / 1000), GREY)
        say(c, *f(s, u / 1000), f"${t}$ K", "mutedtext", "above left" if t > 100 else "below right", gap=3)
    dot(c, f(S3, U3 / 1000), HEAT, 0.11)
    say(c, *f(S3, U3 / 1000), "$300$ K", HEAT, "above left", gap=4)
    a, b = S3 + 1.5, S3 + 5.5
    c.path([f(a, line(a)), f(b, line(a)), f(b, line(b))], color=GREY, width=0.8)
    say(c, *f((a + b) / 2, line(a)), "4 J/K", ENTROPY, "below", gap=3)
    say(c, *f(b, (line(a) + line(b)) / 2), "1200 J", HEAT, "right", gap=3)
    x = 11.2
    say(c, x, 6.2, "the slope")
    say(c, x, 5.2, r"$\dfrac{1200\ \mathrm{J}}{4\ \mathrm{J/K}} = 300\ \mathrm{K}$", HEAT)
    say(c, x, 3.6, "steep is hot", "mutedtext")
    say(c, x, 3.15, "flat is cold", "mutedtext")
    assert abs(1000 * (line(b) - line(a)) - 1200) < 1e-9 and x + 2 < BIG
