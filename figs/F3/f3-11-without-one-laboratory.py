"""F3, Chapter 11, fig:man-without-one-laboratory. The scatter between the laboratories when one of them is left out."""

from _f3_11 import IN, NINE, OUT, S_OUT, near, split, tint, without

from chb.figlib import WIDE, figure


@figure("f3-11-without-one-laboratory", size=(WIDE, 2.45), kind="graph",
        alt="Nine bars. Without L107, L115, L118, L123, L139, L160, L179 or L182 the scatter between the laboratories is between 26 and 30. "
            "Without L137 it is 12.9. A line marks 27.6, the value with all nine.")
def without_one(c):
    def x(v):
        return 0.15 * v
    n = len(NINE)
    for k, name in enumerate(NINE):
        y = 0.27 * (n - 1 - k)
        s = split(without(NINE, name))[2]
        assert (s < 13) == (name == "L137") and (s < 13 or 26 < s < 30)
        color = OUT if name == "L137" else IN
        c.polygon([(0, y - 0.09), (x(s), y - 0.09), (x(s), y + 0.09), (0, y + 0.09)], fill=tint(color, 0.35), color=color, width=0.5)
        c.text((0, y), f"without {name}", pos="left", gap=6, size="footnotesize", color=color if name == "L137" else "ink")
        c.text((max(x(s), x(S_OUT) if s > 20 else 0), y), f"{s:.1f}", pos="right", gap=5, size="footnotesize", color=color)
    c.segment((x(S_OUT), -0.2), (x(S_OUT), 0.27 * n - 0.08), width=0.9, dash="dashed")
    c.text((x(S_OUT), 0.27 * n - 0.08), "all nine: 27.6", pos="above", gap=2)
    c.segment((0, -0.22), (x(32), -0.22), width=0.6)
    for t in (0, 10, 20, 30):
        c.tick((x(t), -0.22))
        c.label((x(t), -0.22), str(t), pos="below", size="footnotesize", tick=True, gap=3)
    c.text((x(16), -0.65), "scatter between the laboratories, mg/kg", pos="center")
    assert near(split(without(NINE, "L137"))[2], 12.9, 1)
