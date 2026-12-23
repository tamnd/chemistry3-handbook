"""F3, Chapter 2, fig:usi-two-roads-to-a-table. How one sulfate can give two printed numbers that do not fit."""

from _f3_02 import CHARGE, GOOD, MOLAR, POINT, tint

from chb.figlib import FULL, figure

FACTOR = CHARGE["SO4"] / MOLAR["SO4"]
START = 11.48                                       # mg/L, the value that the text supposes
assert f"{START * FACTOR:.3f}" == "0.239" and f"{START:.0f}" == "11"
AGAIN = 11 * FACTOR
assert f"{AGAIN:.3f}" == "0.229" and round(100 * (1 - AGAIN / 0.239)) == 4


@figure("f3-02-two-roads-to-a-table", size=(FULL, 2.0), aspect="auto", kind="drawing",
        alt="On the left stands 11.48 milligrams per litre. One road goes up through the factor 2 over 96.06 to the "
            "printed 0.239 milliequivalents per litre. The other road only shortens the number to the printed 11 "
            "milligrams per litre. A dashed road leads a reader from the 11 through the same factor to 0.229, which is 4 "
            "percent lower than 0.239.")
def two_roads(c):
    c.view(0, 381.6, 10, 154)

    def tile(x, y, w, big, small, colour):
        c.rounded_rect(x, y - 15, x + w, y + 15, 4, fill=tint(colour, 0.85), color=colour, width=1.0)
        c.text((x + w / 2, y + 5.5), big, gap=0)
        c.text((x + w / 2, y - 6.5), small, gap=0)

    up, low, mid = 112, 36, 74
    tile(4, mid, 74, "11.48 mg/L", "supposed", "muted")
    c.path([(78, mid + 8), (100, up), (168, up)], width=1.3, arrow="->")
    c.path([(78, mid - 8), (100, low), (168, low)], width=1.3, arrow="->")
    c.text((133, up + 19), r"times $2/96.06$", gap=0)
    c.text((133, up + 8), "then shorten", gap=0)
    c.text((133, low - 9), "only shorten", gap=0)
    tile(170, up, 82, "0.239 meq/L", "printed", GOOD)
    tile(170, low, 82, "11 mg/L", "printed", GOOD)
    c.path([(252, low), (298, low)], color=POINT, width=1.3, dash="dashed", arrow="->")
    c.text((275, low + 19), "a reader:", gap=0, color=POINT)
    c.text((275, low + 8), r"$2/96.06$", gap=0, color=POINT)
    c.rounded_rect(300, low - 11, 378, low + 11, 4, color=POINT, width=1.0)
    c.text((339, low), "0.229 meq/L", gap=0)
    c.path([(252, up), (339, up), (339, low + 13)], color=POINT, width=1.0, arrow="<->")
    c.text((345, up + 8), "4 percent lower", pos="left", gap=0, color=POINT)
    c.text((4, 145), "sulfate, 1963", pos="right", gap=0)
