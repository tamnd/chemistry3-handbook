"""Q1, Chapter 5, fig:hat-nodes-as-surfaces. The balls, planes and cones where the functions of five states are zero."""

from _q1_05 import FULL, INK, POTENTIAL, SQUARE, eye, math, np, page, spot, text, tint

from chb.figlib import FILL, figure

H = 1.95
VIEW = (25, 20)
R, U, N = eye(VIEW)
BALL, FLAT = SQUARE, POTENTIAL
TURN = np.linspace(0, 2 * math.pi, 121)


def sheet(c, pts, col, k):
    c.path([tuple(p) for p in pts], closed=True, color=col, fill=tint(col, k), width=0.8, layer=FILL)


def disc(at, r, up=(0, 0, 1), turn=TURN):
    """The points of a disc around the centre that stands across the direction `up`, on the page."""
    up = np.array(up, float)
    a = np.array([1.0, 0, 0]) if abs(up[0]) < 0.5 else np.array([0, 1.0, 0])
    b = np.cross(up, a)
    return [spot(r * (math.cos(t) * a + math.sin(t) * b), at, 1.0, VIEW) for t in turn]


def ball(c, at, r):
    x, y = at
    for k, s in ((0.62, 1.0), (0.74, 0.78), (0.86, 0.5)):
        c.path([(x - 0.3 * (1 - s) * r + s * r * math.cos(t), y + 0.4 * (1 - s) * r + s * r * math.sin(t)) for t in TURN], closed=True,
               color=BALL if s == 1.0 else None, fill=tint(BALL, k), width=0.8, layer=FILL)


def cap(c, at, r):
    """The upper half of the ball, in front of the plane: the outline above, and the front of the equator below."""
    x, y = at
    e = math.sin(math.radians(VIEW[1]))
    half = np.linspace(0, math.pi, 61)
    top = [(x + r * math.cos(t), y + r * math.sin(t)) for t in half]
    sheet(c, top + [(x - r * math.cos(t), y - e * r * math.sin(t)) for t in half], BALL, 0.66)
    c.path([(x - 0.25 * r + 0.5 * r * math.cos(t), y + 0.42 * r + 0.4 * r * math.sin(t)) for t in TURN], closed=True, color=None, fill=tint(BALL, 0.84), layer=FILL)


def two_planes(c, at, r):
    """Two discs that cross, as four halves; the far ones first."""
    parts = []
    for up, side in (((1, 0, 0), (0, 0, 1)), ((0, 0, 1), (1, 0, 0))):
        up, side = np.array(up, float), np.array(side, float)
        along = np.cross(up, side)
        for s in (1, -1):
            pts = [r * (math.sin(t) * s * side + math.cos(t) * along) for t in np.linspace(0, math.pi, 61)]
            parts.append((float(np.mean([p @ N for p in pts])), pts, up[2]))
    for _, pts, flat in sorted(parts, key=lambda p: p[0]):
        sheet(c, [spot(p, at, 1.0, VIEW) for p in pts], FLAT, 0.62 if flat else 0.78)


def cones(c, at, h):
    r = h * math.sqrt(2)                                          # 3 cos^2 = 1
    assert abs(3 * (h / math.hypot(h, r)) ** 2 - 1) < 1e-12 and round(math.degrees(math.atan2(r, h)), 1) == 54.7
    for s in (-1, 1):
        rim = [spot((r * math.cos(t), r * math.sin(t), s * h), at, 1.0, VIEW) for t in TURN[:-1]]
        ang = [math.atan2(p[1] - at[1], p[0] - at[0]) if s > 0 else math.atan2(at[1] - p[1], p[0] - at[0]) for p in rim]
        i, j = int(np.argmin(ang)), int(np.argmax(ang))
        near = [rim[k % len(rim)] for k in range(min(i, j), max(i, j) + 1)]
        far = [rim[k % len(rim)] for k in range(max(i, j), min(i, j) + len(rim) + 1)]
        low = min((near, far), key=lambda q: s * sum(p[1] for p in q) / len(q)) if s > 0 else min((near, far), key=lambda q: sum(p[1] for p in q) / len(q))
        sheet(c, [at] + low, FLAT, 0.60 if s > 0 else 0.78)
        if s > 0:
            sheet(c, rim, FLAT, 0.84)
        else:
            sheet(c, [at] + low, FLAT, 0.72)


@figure("q1-05-nodes-as-surfaces", size=(FULL, H), kind="drawing",
        alt="Five drawings of surfaces with three axes. 2s: a ball. 2p z: a flat disc across the axis z. 3p z: a smaller ball with a disc through its middle. 3d x z: two discs that cross at right angles. 3d z squared: two cones whose points meet "
            "at the nucleus.")
def surfaces(c):
    page(c, FULL, H)
    y = 2.9
    for k, (name, words) in enumerate((("2s", "a ball"), (r"2p$_z$", "a plane"), (r"3p$_z$", "a ball, a plane"), (r"3d$_{xz}$", "two planes"), (r"3d$_{z^2}$", "two cones"))):
        at = (1.35 + 2.69 * k, y)
        if k == 0:
            ball(c, at, 0.85)
        elif k == 1:
            sheet(c, disc(at, 1.1), FLAT, 0.62)
        elif k == 2:
            ball(c, at, 0.68)
            sheet(c, disc(at, 1.15), FLAT, 0.62)
            cap(c, at, 0.68)
        elif k == 3:
            two_planes(c, at, 1.05)
        else:
            cones(c, at, 0.74)
        text(c, at[0], 1.05, name, INK, size="small")
        text(c, at[0], 0.5, words, BALL if k == 0 else FLAT if k != 2 else INK)
    for k in range(5):
        x = 1.35 + 2.69 * k
        c.arrow((x, y + (0.0 if k in (1, 3) else 0.85 if k == 0 else 0.68 if k == 2 else 0.0)), (x, y + 1.55), color=INK, width=0.7)
        text(c, x + 0.08, y + 1.5, "$z$", INK, "right", gap=1)
