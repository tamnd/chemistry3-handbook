"""P1, Chapter 4, fig:nuc-ray-bends. The ray of Thomson (1897) between two plates, at three voltages.

The still picture of interactive/ray-bends. The patch moves 8 cm in 110 cm at 225 V (thomson1897, second table, first
line), and in proportion to the voltage. The bend is drawn 3 times larger than it was, and the tube is cut short.
"""

from _p1_04 import GLOW, METAL, NEG, TH_SHIFT, TH_VOLT, arc_pts, glass, plate

from chb.figlib import FULL, figure, tint

W, H = 5.35, 2.9
X0, X1, XS = 1.55, 2.75, 4.62          # the plates, and the inside of the end of the tube


def tube(c, x, volt):
    """One tube with its left end at x. volt is the voltage of the upper plate against the lower one."""
    y = 1.5
    glass(c, [(x + 0.1, y + 0.45), (x + 0.75, y + 0.45), (x + 1.25, y + 0.62), (x + 2.9, y + 0.62), (x + 3.75, y + 1.15)]
          + [(x + 3.75 + 0.9 * (p - 0), q) for p, q in arc_pts(0, y, 1.15, 90, -90, 30)][1:-1]
          + [(x + 3.75, y - 1.15), (x + 2.9, y - 0.62), (x + 1.25, y - 0.62), (x + 0.75, y - 0.45), (x + 0.1, y - 0.45)])
    c.rounded_rect(x + 0.22, y - 0.27, x + 0.32, y + 0.27, 0.02, color="ink", width=0.6, fill=tint(METAL, 0.4))
    for dy in (0.06, -0.42):
        c.rounded_rect(x + 0.95, y + dy, x + 1.12, y + dy + 0.36, 0.02, color="ink", width=0.6, fill=tint(METAL, 0.4))
    s = 0 if volt == 0 else (1 if volt > 0 else -1)
    plate(c, x + X0, x + X1, y + 0.36, 0.16, s)
    plate(c, x + X0, x + X1, y - 0.52, 0.16, -s)
    # inside the plates a parabola, then a straight line that starts as if from the middle of the plates
    shift = TH_SHIFT * volt / TH_VOLT
    slope = 3 * shift / 110
    pts = [(x + 0.34, y), (x + X0, y)]
    lx = X1 - X0
    pts += [(x + X0 + lx * t, y + slope * lx * t * t / 2) for t in (i / 12 for i in range(1, 13))]
    end = 4.7 - (0.12 if shift else 0)
    pts.append((x + end, y + slope * (end - (X0 + X1) / 2)))
    c.path(pts, color=NEG, width=1.4)
    c.circle(pts[-1], 0.1, color=None, fill=GLOW)
    return shift


@figure("p1-04-ray-bends", size=(FULL, 1.75), kind="apparatus",
        alt="Three tubes. In each one a blue ray comes from the cathode at the left, passes through two slits and between two "
            "metal plates, and makes a green spot on the glass at the right. With no voltage the spot is in the middle. "
            "With the upper plate negative the ray bends down. With the upper plate positive it bends up by the same "
            "amount.")
def ray_bends(c):
    assert round(TH_VOLT) == 225
    for i, (volt, name) in enumerate(((0, "no voltage"), (-TH_VOLT, "upper plate negative, 225 V"),
                                      (TH_VOLT, "upper plate positive, 225 V"))):
        x = (W + 0.35) * i
        shift = tube(c, x, volt)
        c.text((x + 2.6, 2.95), name, pos="above", gap=0)
        say = "0" if shift == 0 else f"{abs(shift):.0f} cm {'up' if shift > 0 else 'down'}"
        c.text((x + 2.6, 0.12), say, pos="below", gap=0, color=GLOW)
