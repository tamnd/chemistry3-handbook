"""F6, Chapter 11, fig:irb-same-lines. The strongest line of two kinds of lead, and the difference in a lens."""

from _f6_11 import FULL, GREY, INK, SOURCE, bold, figure, page, rect, say

LIGHT = "#A78BFA"


@figure("f6-11-same-lead-same-lines", size=(FULL, 2.4), aspect="auto", kind="spectrum",
        alt="Two dark strips over a scale of wavelength from 4000 to 4100 angstrom, one for common lead and one for lead from a uranium mineral. In both stands one violet line at 4058. At the right a round lens shows the two lines a little apart, 0.0043 angstrom, drawn a thousand times too large.")
def lines(c):
    page(c, FULL, 2.4)
    x = lambda a: 0.3 + (a - 4000) * 0.075
    for y, name in ((4.0, "common lead"), (2.0, "lead from a uranium mineral")):
        rect(c, x(4000), y, x(4100), y + 1.0, INK, "#111827", 0.8)
        c.segment((x(4058), y + 0.03), (x(4058), y + 0.97), color=LIGHT, width=2.4)
        say(c, x(4000), y + 1.3, bold(name), pos="right")
    c.segment((x(4000), 1.5), (x(4100), 1.5), color=GREY, width=1.1)
    for a in (4000, 4020, 4040, 4060, 4080, 4100):
        c.segment((x(a), 1.42), (x(a), 1.58), color=GREY, width=1.0)
        say(c, x(a), 1.12, str(a), color=GREY)
    say(c, x(4050), 0.5, r"wavelength in \AA", color=GREY)
    m, r = (11.0, 3.6), 1.75
    c.segment((x(4058) + 0.1, 4.6), (m[0] - 1.45, m[1] + 0.98), color=GREY, width=0.8, dash="dashed")
    c.segment((x(4058) + 0.1, 2.4), (m[0] - 1.45, m[1] - 0.98), color=GREY, width=0.8, dash="dashed")
    c.circle(m, r, color=GREY, fill="#111827", width=2.2)
    d = 4.3 * 0.075 / 2                                 # 0.0043 angstrom, a thousand times too large
    c.segment((m[0] - r, m[1]), (m[0] + r, m[1]), color=GREY, width=0.8)
    c.segment((m[0] - d, m[1] + 0.05), (m[0] - d, m[1] + 1.5), color=LIGHT, width=2.2)
    c.segment((m[0] + d, m[1] - 0.05), (m[0] + d, m[1] - 1.5), color=LIGHT, width=2.2)
    say(c, m[0], 1.4, [r"difference 0.0043 \AA", "a thousand times too large"], color=SOURCE)
