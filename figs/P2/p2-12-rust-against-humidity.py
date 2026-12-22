"""P2, Chapter 12, fig:cor-rust-against-humidity. Steel in moist air, after Vernon as Park (2004) reports it."""

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

POINTS = ((70, 7), (75, 8), (99, 12))                                        # percent; times the loss in clean air at 100
SALT = 75.3                                                       # percent (Park 2004; Greenspan 1977)
t = 25.0
assert round(75.5164 + 0.0398321 * t - 0.265459e-2 * t ** 2 + 0.2848e-4 * t ** 3, 1) == SALT


@figure("p2-12-rust-against-humidity", size=(WIDE, 2.6), aspect="auto", kind="graph",
        alt="The loss of steel against the relative humidity, in air with a hundredth of a percent of sulfur dioxide. One "
            "is the loss in clean air at 100 percent. The three points are 7 at 70 percent, 8 at 75 percent and 12 at 99 "
            "percent. Below 60 percent there is little loss. A dashed line at 75 percent marks where table salt begins "
            "to draw water from the air.")
def humidity(c):
    ph.plot_frame(c, 40, 100, 0, 14, x="\\mathrm{relative\\ humidity}", xunit="\\%", y="\\mathrm{loss}", yunit="",
                  xticks=[40, 50, 60, 70, 80, 90, 100], yticks=[0, 2, 4, 6, 8, 10, 12, 14])
    c.path([(40, 0), (60, 0), (60, 0.5), (40, 0.5)], closed=True, color=None, fill="accent")
    c.text((50, 1.4), "little rust")
    for p in POINTS:
        c.point(p, color="accent", r=3)
    c.segment((SALT, 0), (SALT, 13.2), color="muted", width=0.9, dash="dashed")
    c.text((SALT - 1, 12.4), "table salt draws water", pos="left", gap=0, color="muted")
    c.text((SALT - 1, 11.3), "from the air above 75\\%", pos="left", gap=0, color="muted")
    c.point((100, 1), r=3, hollow=True)
    c.text((94.5, 3.4), "clean air", pos="left", gap=0)
    c.segment((95, 3.1), (99.2, 1.4), color="ink", width=0.5)
