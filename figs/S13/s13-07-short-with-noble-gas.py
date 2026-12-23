"""S13, Chapter 7, fig:roo-short-with-noble-gas. What the bracket [Ne] stands for."""

from _s13 import page

from chb.figlib import FULL, figure, tint


def config(*parts):
    return r"\,".join(rf"{n}\mathrm{{{x}}}^{{{k}}}" for n, x, k in parts)


@figure("s13-07-short-with-noble-gas", size=(FULL, 1.35), kind="drawing",
        alt="Three lines. Neon: 1s2 2s2 2p6 in a grey field. Sodium, long: the same grey field and then 3s1. Sodium, short: the sign Ne in square "
            "brackets in a grey field, and then 3s1.")
def short(c):
    page(c, FULL, 1.35)
    inner = config((1, "s", 2), (2, "s", 2), (2, "p", 6))
    for k, (name, core, rest) in enumerate((("neon", inner, ""), ("sodium, long", inner, config((3, "s", 1))),
                                            ("sodium, short", r"[\mathrm{Ne}]", config((3, "s", 1))))):
        y = 2.8 - 1.1 * k
        c.text((0.5, y), name, pos="right")
        w = 1.6 if k < 2 else 0.7
        c.rounded_rect(5.6 - w, y - 0.38, 5.6 + w, y + 0.38, 0.1, color="muted", width=0.6, fill=tint("muted", 0.85))
        c.label((5.6, y), core, pos="center", size="large")
        if rest:
            c.label((7.45, y), rest, pos="right", size="large")
    c.path([(3.95, 1.25), (4.85, 1.0)], color="muted", width=0.5, dash="dotted")
    c.path([(7.25, 1.25), (6.35, 1.0)], color="muted", width=0.5, dash="dotted")
    c.text((9.0, 1.7), "the last electron", pos="right", color="mutedtext")
    c.text((9.0, 0.6), "[Ne] is the ten electrons of neon", pos="right", color="mutedtext", size="footnotesize")
