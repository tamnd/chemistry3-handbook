"""P4, Chapter 13, fig:jum-eigen-in-gottingen. A sound that dies, a reaction as fast as the sound, and one single push."""

from _p4_13 import FULL, HIDDEN, PUSH, USED, card, frame, lines, math, np, page, tint, UNDER, way

from chb.figlib import figure


@figure("p4-13-eigen-in-gottingen", size=(FULL, 2.7), kind="drawing",
        alt="Three cards. First: a sound wave in blue water becomes smaller and smaller. Second: a sound wave and a second wave that runs behind it, for the reaction cannot quite follow. Third: a single step "
            "with a curve that goes to its new rest.")
def story(c):
    page(c, FULL, 2.7)
    for i, (a, b) in enumerate((("A sound in sea water", "dies too soon."), ("A reaction is as fast", "as the sound, and lags."), ("And with one push", "in place of a sound?"))):
        x0 = 0.05 + 4.5 * i
        card(c, x0, 1.55, x0 + 4.35, 6.4)
        c.text((x0 + 0.35, 6.0), str(i + 1), pos="center", color=PUSH)
        lines(c, x0 + 2.17, 1.0, a, b)
    c.polygon([(0.05, 2.2), (4.4, 2.2), (4.4, 5.3), (0.05, 5.3)], fill=tint(USED, 0.85), color=None, layer=UNDER)
    t = np.linspace(0, 1, 400)
    c.path(np.stack([0.35 + 3.8 * t, 3.75 + 1.3 * np.exp(-2.6 * t) * np.sin(2 * math.pi * 7 * t)], axis=1), color=USED, width=1.8)
    for shift, amp, colour in ((0, 1.2, USED), (0.72, 0.85, HIDDEN)):
        c.path(np.stack([4.85 + 3.7 * t, 3.75 + amp * np.sin(2 * math.pi * 2 * t - shift)], axis=1), color=colour, width=1.9)
    c.text((5.35, 5.35), "sound", pos="right", gap=0, color=USED)
    c.text((7.0, 2.1), "reaction", pos="right", gap=0, color=HIDDEN)
    f = frame(c, (-1, 5), (0, 1.1), (9.4, 2.1, 12.9, 5.3))
    c.path([tuple(f(-1, 0.1)), tuple(f(0, 0.1)), tuple(f(0, 0.95)), tuple(f(5, 0.95))], color=USED, width=1.4, dash="dashed")
    f.curve(lambda u: 0.1 if u < 0 else 0.95 - 0.85 * math.exp(-u), -1, 5, color=HIDDEN, width=2.2, n=300)
    c.text(f(0.2, 1.06), "one push", pos="right", gap=0, color=PUSH)
