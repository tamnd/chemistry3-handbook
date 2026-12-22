"""S13, Chapter 1, fig:ray-light-or-particle. Two ideas, their forecasts for the test with the plates, and the result."""

from _s13_01 import ELECTRON, GLOW, WIDE, figure, page
from _s13_tags import box, link


@figure("s13-01-light-or-particle", size=(WIDE, 2.0), kind="drawing",
        alt="Two rows of boxes. The ray is a wave like light, so a charged plate does nothing, and this is crossed out. The ray is "
            "small bodies with a minus charge, so the spot goes to the plus plate, and this has a check mark: it is what was seen.")
def ideas(c):
    page(c, WIDE, 2.0)
    c.text((1.95, 4.75), "idea", pos="center", color="mutedtext")
    c.text((7.2, 4.75), "forecast for the plates", pos="center", color="mutedtext")
    for k, (idea, then, ok) in enumerate(((["a wave,", "like light"], ["the spot stays", "in the middle"], False),
                                          (["small bodies", "with a minus"], ["the spot goes to", "the plus plate"], True))):
        y = 3.6 - 2.0 * k
        a = box(c, 1.95, y, 3.1, 1.3, idea, ELECTRON if ok else "#6B7280")
        b = box(c, 7.2, y, 3.5, 1.3, then, GLOW if ok else "#6B7280", strong=ok)
        link(c, a, b, "so")
        if ok:
            c.path([(9.35, y), (9.55, y - 0.25), (10.0, y + 0.35)], color=GLOW, width=2.4)
            c.text((9.75, y - 0.75), "seen", pos="center", color=GLOW)
        else:
            for s in (1, -1):
                c.segment((9.45, y - 0.25 * s), (9.95, y + 0.25 * s), color="ink", width=1.8)
            c.text((9.75, y - 0.75), "not seen", pos="center")
