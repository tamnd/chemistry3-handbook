"""O3, Chapter 14: cool it down."""

from _o3_14 import line, often
from _o3_14_draw import FULL, page, model, np, words, figure


@figure("o3-14-cool-it-down", size=(FULL, 2.4), aspect="auto", kind="spectrum",
        alt="Four small spectra with one pass of 5 kJ/mol. At 60 K one sharp line, at 40 K one broader line, at 32 K a flat "
            "hump, and at 25 K two lines.")
def cool_it_down(c):
    page(c, FULL, 2.4)
    f = np.linspace(-2200, 2200, 441)
    for k, (t, say) in enumerate(((60.0, "one line"), (40.0, "one broad line"), (32.0, "a hump"), (24.0, "two lines"))):
        x = 0.2 + 3.32 * k
        e = line(f, 2500.0, often(t, 5.0))
        c.segment((x, 1.75), (x + 3.0, 1.75), color="ink", width=0.7)
        c.path([(x + 1.5 + v / 2200 * 1.5, 1.8 + 3.1 * h / float(e.max())) for v, h in zip(f, e, strict=True)], color="ink", width=1.3)
        words(c, x + 1.5, 1.35, f"{t:.0f} K")
        words(c, x + 1.5, 0.9, say, "mutedtext")
    words(c, 0.2, 5.7, "pass: 5 kJ/mol", pos="right")
    words(c, 0.2, 0.3, "two places, 2,500 Hz apart; each curve is drawn to its own height", "mutedtext", "right")
    model(c, 13.3, 5.7)
