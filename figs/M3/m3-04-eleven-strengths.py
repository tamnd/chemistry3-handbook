"""M3, Chapter 4, section 2. Yield strength and tensile strength of the eleven bars."""

# names
from _m3 import arrow, dot, page, rect, says, words
from _m3_04 import NAMES, TINTS, bars, kind, numbers

from chb.figlib import BACK, FULL, MARK, figure
# end

H = 3.3


@figure("m3-04-eleven-strengths", size=(FULL, H), aspect="auto", kind="graph",
        alt="Eleven rows, one for each bar. An open square marks the yield strength and a filled dot the tensile strength in megapascals. Steel 1018: 390 and 405, 378 and 394. Steel 4130: 337 and 452, 364 and 486. Brass: 304 and 386, 254 and 333, 274 and 363. Copper: 197 and 209, 253 and 260. Aluminium: 274 and 311, 223 and 261. In steel 1018 and in copper the two marks nearly touch.")
def strengths(c):
    page(c, FULL, H)
    x0, x1, top, step = 3.1, 12.4, 7.7, 0.52

    def at(v):
        return x0 + (x1 - x0) * v / 500

    bottom = top - 10 * step - 0.35
    for v in (0, 100, 200, 300, 400, 500):
        c.segment((at(v), bottom), (at(v), top + 0.25), color="light", width=0.7, layer=BACK)
        words(c, at(v), bottom - 0.3, str(v))
    c.path([(x0, bottom), (x1 + 0.3, bottom)], arrow="->", width=1.0)
    words(c, (x0 + x1) / 2, bottom - 0.78, "stress in MPa", colour="mutedtext")
    for k, name in enumerate(bars()):
        y, n, colour = top - k * step, numbers(name), TINTS[kind(name)]
        words(c, x0 - 0.2, y, f"{NAMES[kind(name)]}, {name[-1]}", pos="left", gap=0)
        c.segment((at(n["yield"]), y), (at(n["strength"]), y), color=colour, width=3.0)
        a = at(n["yield"])
        rect(c, a - 0.1, y - 0.1, a + 0.1, y + 0.1, colour=colour, width=1.4, fill="#ffffff", layer=MARK)
        dot(c, at(n["strength"]), y, colour=colour, r=0.12)
        if k == 3:
            words(c, a - 0.15, y, "yield", pos="left", colour="mutedtext")
            words(c, at(n["strength"]) + 0.15, y, "strength", pos="right", colour="mutedtext")
    says(c, 13.35, 0.3, "measured by the class, our own evaluation")
