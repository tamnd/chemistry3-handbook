"""Shared by the figures of F2, Chapter 1: the kitchen, the people in it, and the small things that can hurt somebody.

A drawing is in centimetres of its own page unless its program says so. A thing stands with the middle of its floor at (x, y). The
colours say one thing in the whole chapter: HOT is what can hurt, WATER is water, CALM is a change that makes it less likely, WAY is the
way of a person.
"""

import math

from chb.figlib import tint

HOT = "#B3471B"          # heat, hot oil, the thing that can hurt
WATER = "#3B78A8"
OIL = "#C08A1E"
STEEL = "#5F6B78"
SKIN = "#C98F62"
CALM = "#0F6868"         # a change that lowers a risk
WAY = "#1D4ED8"          # the way of a person
WOOD = "#8A6A2F"
CLOTH = ("#4C7391", "#5B3E8C", "#8A5A2B", "#3F7D55")
HAIR = "#3D2B1F"


def words(c, x, y, lines, size="footnotesize", color="ink", step=0.36, pos="center"):
    """Lines of text, the first one with its middle at y. Gives the y of the next line."""
    for line in [lines] if isinstance(lines, str) else lines:
        if line:
            c.text((x, y), r"\strut " + line, pos=pos, size=size, color=color, gap=0)
        y -= step
    return y


def number(c, p, n, colour="ink", r=0.2):
    c.circle(p, r, fill=colour, color="white", width=0.8)
    c.text(p, str(n), color="white", gap=0, size="footnotesize")


def person(c, x, y, h, cloth=CLOTH[0], arms=(), hair=HAIR, legs=0.12, lean=0.0, head=None):
    """A person of the height h. Each arm is a list of points from the shoulder to the hand, in parts of h, measured from (x, y)."""
    def p(u, v):
        return (x + h * (u + lean * v), y + h * v)
    w = 9 * h / 3.0
    for s in (-1, 1):
        c.path([p(0.065 * s, 0.4), p(legs * 0.62 * s, 0.03)], color=tint("ink", 0.45), width=w * 1.1)
        c.path([p(legs * 0.62 * s - 0.02, 0.012), p(legs * 0.62 * s + 0.055 * (s if len(arms) != 1 else 1), 0.012)], color="ink", width=w * 0.35)
    r = head or 0.105
    c.path([p(-0.12, 0.36), p(-0.13, 0.55), p(-0.12, 0.7), p(-0.06, 0.76), p(0.06, 0.76), p(0.12, 0.7), p(0.13, 0.55), p(0.12, 0.36)],
           closed=True, fill=cloth, color=cloth, width=0.8)
    c.path([p(0, 0.74), p(0, 0.82)], color=SKIN, width=w)
    c.circle(p(0, 0.76 + r), r * h, fill=tint(SKIN, 0.35), color=SKIN, width=0.7)
    c.path([p(r * 1.03 * math.cos(math.radians(a)), 0.76 + r + r * 1.03 * math.sin(math.radians(a))) for a in range(5, 180, 7)]
           + [p(-0.45 * r, 0.76 + 1.5 * r), p(0.45 * r, 0.76 + 1.45 * r)], closed=True, fill=hair, color=hair, width=0.5)
    for arm in arms:
        pts = [p(*q) for q in arm]
        for q in pts[:-1]:
            c.circle(q, 0.0365 * h, fill=tint(cloth, 0.18), color=None)
        c.path(pts, color=tint(cloth, 0.18), width=w * 0.72)
        c.circle(pts[-1], 0.036 * h, fill=tint(SKIN, 0.2), color=SKIN, width=0.5)


def gas(c, x, y, w=1.1, n=6, on=True):
    """The flames of a stove under a pan, w wide, or a cold burner."""
    c.rounded_rect(x - 0.4 * w, y, x + 0.4 * w, y + 0.09, 0.03, fill=STEEL, color=None)
    for i in range(n if on else 0):
        u, h = x - 0.4 * w + 0.8 * w * i / (n - 1), 0.27
        c.path([(u - 0.08, y + 0.09), (u - 0.09, y + 0.2), (u, y + 0.09 + h), (u + 0.09, y + 0.2), (u + 0.08, y + 0.09)], closed=True,
               fill="#E07A1F", color=None)


def pan(c, x, y, w=1.7, h=0.5, side=-1, handle=1.7, oil=0.45, lid=False):
    """A pan from the side. The handle points to the left (side=-1), to the right (1) or away from you (0). Gives the end of the handle."""
    if side:
        a, b = x + side * w / 2, x + side * (w / 2 + handle)
        c.path([(a, y + 0.72 * h), (b, y + 1.0 * h)], color="ink", width=3.4)
    else:
        c.rounded_rect(x - 0.14, y + 0.9 * h, x + 0.14, y + 1.35 * h, 0.05, fill="ink", color=None)
    if oil:
        c.polygon([(x - 0.46 * w, y + 0.06), (x + 0.46 * w, y + 0.06), (x + (0.46 + 0.04 * oil) * w, y + oil * h), (x - (0.46 + 0.04 * oil) * w, y + oil * h)],
                  fill=tint(OIL, 0.35), color=None)
    c.path([(x - w / 2, y + h), (x - 0.46 * w, y), (x + 0.46 * w, y), (x + w / 2, y + h)], width=1.6, color="ink")
    if lid:
        c.path([(x - 0.52 * w, y + h), (x - 0.4 * w, y + h + 0.17), (x + 0.4 * w, y + h + 0.17), (x + 0.52 * w, y + h)], closed=True,
               fill=tint(STEEL, 0.6), width=0.9)
        c.circle((x, y + h + 0.24), 0.07, fill="ink", color=None)
    return (x + side * (w / 2 + handle), y + h)


def stove(c, x0, x1, y0, y1, on=True):
    """The front of a cooker."""
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=tint(STEEL, 0.78), width=0.9)
    w, h = x1 - x0, y1 - y0
    c.rounded_rect(x0 + 0.14 * w, y0 + 0.16 * h, x1 - 0.14 * w, y0 + 0.66 * h, 0.08, fill=tint(STEEL, 0.4), width=0.7)
    c.segment((x0 + 0.14 * w, y0 + 0.73 * h), (x1 - 0.14 * w, y0 + 0.73 * h), width=1.6, color=STEEL)
    for i in range(4):
        q = (x0 + w * (0.2 + 0.2 * i), y0 + 0.87 * h)
        c.circle(q, 0.1, fill="white", width=0.7)
        a = math.radians(40 if on and i == 1 else 90)
        c.segment(q, (q[0] + 0.09 * math.cos(a), q[1] + 0.09 * math.sin(a)), width=1.0, color=HOT if on and i == 1 else "ink")


def towel(c, x, y, w=0.8, h=1.7, colour=CLOTH[3]):
    """A towel that hangs from (x, y) down."""
    c.path([(x - w / 2, y), (x + w / 2, y), (x + 0.52 * w, y - 0.6 * h), (x + 0.44 * w, y - h), (x + 0.1 * w, y - 0.96 * h), (x - 0.3 * w, y - 1.03 * h),
            (x - 0.5 * w, y - 0.95 * h)], closed=True, fill=tint(colour, 0.5), color=colour, width=0.8)
    for k in (0.2, 0.3):
        c.path([(x - 0.5 * w, y - k * h), (x + 0.505 * w, y - k * h)], color=colour, width=0.9)


def glass(c, x, y, w=0.5, h=0.7, fill=0.6, spoon=False, colour=WATER):
    if spoon:
        c.path([(x - 0.1 * w, y + 0.12 * h), (x + 0.62 * w, y + 1.5 * h)], color=STEEL, width=1.8)
    if fill:
        c.polygon([(x - 0.42 * w, y + 0.03), (x + 0.42 * w, y + 0.03), (x + 0.46 * w, y + fill * h), (x - 0.46 * w, y + fill * h)], fill=tint(colour, 0.5),
                  color=None)
    c.path([(x - w / 2, y + h), (x - 0.42 * w, y), (x + 0.42 * w, y), (x + w / 2, y + h)], width=1.0)


def flask(c, x, y, w, h, colour=WATER, fill=0.6, cap=True, label="", neck=0.4, k=0.55, tone="#8FA9B8"):
    """A bottle from the side, open or with a cap. The label "~" is a label with three lines that nobody can read."""
    n, s = neck * w / 2, 0.68 * h
    if fill:
        top = min(fill, 0.68) * h
        c.polygon([(x - w / 2 + 0.03, y + 0.03), (x + w / 2 - 0.03, y + 0.03), (x + w / 2 - 0.03, y + top), (x - w / 2 + 0.03, y + top)], fill=tint(colour, k),
                  color=None)
    c.path([(x - n, y + h), (x - n, y + 0.86 * h), (x - w / 2, y + s), (x - w / 2, y), (x + w / 2, y), (x + w / 2, y + s), (x + n, y + 0.86 * h), (x + n, y + h)],
           width=1.0, color=tone if tone != "#8FA9B8" else "ink")
    if cap:
        c.rounded_rect(x - n - 0.05, y + h - 0.02, x + n + 0.05, y + h + 0.2, 0.03, fill=STEEL, color=None)
    if label:
        c.rounded_rect(x - 0.42 * w, y + 0.16 * h, x + 0.42 * w, y + 0.56 * h, 0.04, fill="white", width=0.6)
        if label == "~":
            for k in (0.27, 0.36, 0.45):
                c.segment((x - 0.27 * w, y + k * h), (x + (0.27 if k > 0.3 else 0.08) * w, y + k * h), width=0.7)
        else:
            words(c, x, y + 0.36 * h, label, size="scriptsize")


def bag(c, x, y, w=1.0, h=0.75, colour=CLOTH[1]):
    """A school bag on the floor."""
    c.path([(x - 0.18 * w, y + h), (x - 0.16 * w, y + 1.28 * h), (x + 0.16 * w, y + 1.28 * h), (x + 0.18 * w, y + h)], color=colour, width=1.8)
    c.rounded_rect(x - w / 2, y, x + w / 2, y + h, 0.16, fill=tint(colour, 0.45), color=colour, width=0.9)
    c.rounded_rect(x - 0.32 * w, y + 0.08, x + 0.32 * w, y + 0.5 * h, 0.08, fill=tint(colour, 0.7), color=colour, width=0.7)


def knife(c, tip, angle=0.0, size=1.0, handle=WOOD):
    """A kitchen knife. The tip is at `tip`, and the handle lies in the direction `angle`; the edge is on the right of it."""
    a = math.radians(angle)

    def p(u, v):
        return (tip[0] + size * (u * math.cos(a) - v * math.sin(a)), tip[1] + size * (u * math.sin(a) + v * math.cos(a)))
    c.path([p(0, 0), p(0.35, 0.13), p(1.75, 0.15), p(1.75, -0.2), p(0.6, -0.17), p(0.2, -0.08)], closed=True, fill=tint(STEEL, 0.75), color=STEEL, width=0.8)
    c.path([p(1.75, 0.15), p(2.75, 0.13), p(2.8, 0.0), p(2.75, -0.08), p(1.75, -0.08)], closed=True, fill=tint(handle, 0.2), color=handle, width=0.8)


def wavy(c, p, q, colour=HOT, width=1.2, waves=3, high=0.08):
    """A bent arrow: heat, steam or vapour."""
    dx, dy = q[0] - p[0], q[1] - p[1]
    n = math.hypot(dx, dy)
    pts = []
    for i in range(41):
        t = i / 40
        s = high * math.sin(2 * math.pi * waves * t) * min(1, 6 * (1 - t))
        pts.append((p[0] + dx * t - s * dy / n, p[1] + dy * t + s * dx / n))
    c.path(pts, color=colour, width=width, arrow="->")


def bend(c, p, q, up=0.6, colour=HOT, width=1.5, **kw):
    """An arrow in a bow from p to q; up is the height of the bow to the left of the way."""
    dx, dy = q[0] - p[0], q[1] - p[1]
    n = math.hypot(dx, dy)
    c.path([(p[0] + dx * t - up * 4 * t * (1 - t) * dy / n, p[1] + dy * t + up * 4 * t * (1 - t) * dx / n) for t in [i / 24 for i in range(25)]],
           color=colour, width=width, arrow="->", **kw)


FLOOR, TOP = 0.35, 3.05


def kitchen(c):
    """The kitchen of the opening, 13.4 wide and 7.2 high."""
    c.segment((0, FLOOR), (13.4, FLOOR), width=0.9)
    # the window with its curtain
    c.polygon([(7.5, 4.35), (9.5, 4.35), (9.5, 6.75), (7.5, 6.75)], fill=tint(WATER, 0.88), width=0.8)
    c.segment((8.5, 4.35), (8.5, 6.75), width=0.7)
    c.segment((7.3, 6.8), (9.7, 6.8), width=1.6, color=WOOD)
    # the door, and the cook who talks to somebody outside
    c.polygon([(10.75, FLOOR), (13.0, FLOOR), (13.0, 6.3), (10.75, 6.3)], fill=tint(OIL, 0.88), width=1.0)
    c.polygon([(13.0, FLOOR), (13.4, FLOOR - 0.12), (13.4, 6.42), (13.0, 6.3)], fill=tint(WOOD, 0.45), width=0.8)
    person(c, 12.05, FLOOR + 0.12, 4.4, cloth=CLOTH[1], arms=[[(0.12, 0.7), (0.18, 0.55), (0.14, 0.44)], [(-0.12, 0.7), (-0.19, 0.57), (-0.12, 0.47)]])
    bag(c, 10.35, FLOOR, 0.95, 0.7)
    # the counter and the cooker
    c.polygon([(5.6, FLOOR), (9.6, FLOOR), (9.6, TOP), (5.6, TOP)], fill=tint(WOOD, 0.72), width=0.9)
    for x in (6.6, 7.6, 8.6):
        c.segment((x, FLOOR), (x, TOP - 0.16), width=0.5)
        c.circle((x + 0.14, 2.1), 0.05, fill="ink", color=None)
    stove(c, 2.7, 5.6, FLOOR, TOP)
    c.polygon([(2.62, TOP), (9.7, TOP), (9.7, TOP + 0.14), (2.62, TOP + 0.14)], fill=tint(STEEL, 0.4), width=0.8)
    y = TOP + 0.14
    gas(c, 4.3, y)
    pan(c, 4.3, y + 0.38, side=-1, handle=1.75)
    c.segment((5.15, 6.15), (6.75, 6.15), width=1.6, color=STEEL)
    towel(c, 5.62, 6.15, w=0.85, h=2.2)
    glass(c, 6.75, y, 0.55, 0.75, spoon=True)
    flask(c, 7.75, y, 0.62, 1.55, colour=OIL, fill=0.55, cap=False)
    person(c, 1.15, FLOOR, 2.75, cloth=CLOTH[2], arms=[[(0.1, 0.7), (0.19, 0.94), (0.2, 1.17)], [(-0.12, 0.7), (-0.17, 0.55), (-0.13, 0.42)]], head=0.13)


def table(c, x0, x1, y, floor=0.0, thick=0.16, legs=True, colour=WOOD):
    """A bench or a table with its top at y."""
    if legs:
        for x in (x0 + 0.25, x1 - 0.25):
            c.polygon([(x - 0.1, floor), (x + 0.1, floor), (x + 0.1, y - thick), (x - 0.1, y - thick)], fill=tint(colour, 0.5), width=0.6)
    c.polygon([(x0, y - thick), (x1, y - thick), (x1, y), (x0, y)], fill=tint(colour, 0.45), width=0.9)


def candle(c, x, y, h=0.7, w=0.22, flame=0.45):
    c.polygon([(x - w / 2, y), (x + w / 2, y), (x + w / 2, y + h), (x - w / 2, y + h)], fill="white", width=0.8)
    c.segment((x, y + h), (x, y + h + 0.1), width=1.0)
    if flame:
        f, b = flame, y + h + 0.07
        c.path([(x, b), (x + 0.2 * f, b + 0.12 * f), (x + 0.24 * f, b + 0.35 * f), (x, b + f), (x - 0.24 * f, b + 0.35 * f), (x - 0.2 * f, b + 0.12 * f)],
               closed=True, smooth=True, fill="#E07A1F", color=None)


def puddle(c, x, y, w=1.4, h=0.16, colour=WATER):
    c.path([(x + w / 2 * math.cos(t), y + h / 2 * math.sin(t)) for t in [i * math.pi / 18 for i in range(36)]], closed=True, fill=tint(colour, 0.5), color=colour,
           width=0.6)


def hand(c, tip, angle=0.0, size=1.0, cloth=CLOTH[0], glove=None):
    """A flat hand from the side with a piece of the arm. The finger tips are at `tip`, the arm goes away in the direction `angle`."""
    a = math.radians(angle)

    def p(u, v):
        return (tip[0] + size * (u * math.cos(a) - v * math.sin(a)), tip[1] + size * (u * math.sin(a) + v * math.cos(a)))
    skin = glove or SKIN
    c.path([p(0, 0), p(0.05, 0.1), p(0.7, 0.2), p(1.1, 0.24), p(1.9, 0.2), p(1.9, -0.2), p(1.1, -0.22), p(0.62, -0.1), p(0.08, -0.08)], closed=True,
           fill=tint(skin, 0.55), color=skin, width=0.9)
    c.path([p(1.05, -0.2), p(0.75, -0.36), p(0.5, -0.38), p(0.46, -0.28), p(0.72, -0.12)], fill=tint(skin, 0.55), color=skin, width=0.9)
    c.path([p(1.85, 0.27), p(1.85, -0.27), p(2.7, -0.3), p(2.7, 0.3)], closed=True, fill=tint(cloth, 0.35), color=cloth, width=0.8)


def frame(c, x0, y0, x1, y1, colour="light", width=0.8, fill=None):
    c.rounded_rect(x0, y0, x1, y1, 0.12, fill=fill, color=colour, width=width)


FIELDS = {"R": (HOT, ["ecognize", "the hazards"]), "A": (OIL, ["ssess", "the risk"]), "M": (CALM, ["inimize it"]), "P": (WATER, ["repare for", "the emergency"]),
          "W": ("ink", ["Where does it go", "when I am finished?"]), "S": ("ink", ["What would", "make me stop?"])}


SHORT = {"R": "ecognize", "A": "ssess", "M": "inimize", "P": "repare", "W": "Where to?", "S": "Stop when"}


def sheet_high(head, rows, step=0.38, short=False):
    """The height of a sheet, which its program needs for the size of the drawing."""
    return (0.62 if head else 0) + sum(max(len(lines), 2 if len(FIELDS[k][1]) > 1 and not short else 1) * step + 0.24 for k, lines in rows)


def sheet(c, x0, x1, top, head, rows, label=3.7, step=0.38, hand=True, show=None, short=False):
    """The sheet with four questions, from its top edge down. rows is a list of (letter, lines); the letters W and S are the two lines below the
    fields. Gives the y of the lower edge and the middle of each field."""
    show = show or {}
    high = {k: sheet_high(None, [(k, lines)], step, short) for k, lines in rows}
    low = top - sheet_high(head, rows, step, short)
    c.polygon([(x0, low), (x1, low), (x1, top), (x0, top)], fill="white", width=1.1)
    y = top
    if head:
        c.polygon([(x0, top - 0.62), (x1, top - 0.62), (x1, top), (x0, top)], fill=tint("ink", 0.9), width=1.1)
        for x, name, word in head:
            c.text((x0 + x, top - 0.31), r"\strut " + (r"\textcolor{black!55}{" + name + "} " if name else "") + (r"\textit{" + word + "}" if word else ""), pos="right", gap=0, size="footnotesize")
        y -= 0.62
    mid = {}
    for k, lines in rows:
        colour, words_of = FIELDS[k] if not short else (FIELDS[k][0], [SHORT[k]])
        h = high[k]
        if y < top:
            c.segment((x0, y), (x1, y), width=0.6)
        four = k in "RAMP"
        if four:
            c.polygon([(x0, y - h), (x0 + 0.52, y - h), (x0 + 0.52, y), (x0, y)], fill=tint(colour, 0.0), color=None)
            c.text((x0 + 0.26, y - h / 2), r"\textbf{" + k + "}", color="white", gap=0, size="normalsize")
        v = y - h / 2 + (len(words_of) - 1) * step / 2
        for i, w in enumerate(words_of):
            c.text((x0 + (0.66 if four else 0.14), v - i * step), r"\strut " + (k if four and i == 0 else "") + w, pos="right", gap=0, size="footnotesize", color=colour)
        v = y - h / 2 + (len(lines) - 1) * step / 2
        for i, w in enumerate(lines):
            if w:
                c.text((x0 + label, v - i * step), r"\strut " + (r"\textit{" + w + "}" if hand else w), pos="right", gap=0, size="footnotesize", color=show.get((k, i), "ink"))
        mid[k] = y - h / 2
        y -= h
    c.segment((x0 + label - 0.18, low), (x0 + label - 0.18, top - (0.62 if head else 0)), width=0.6)
    c.polygon([(x0, low), (x1, low), (x1, top), (x0, top)], width=1.1)
    return low, mid


def slice_(c, x, y, h=2.6, w=0.62, lean=0.55, holes=(), colour=OIL, fill=0.62, patch=()):
    """One slice of a set, seen from the side and a little from the front. A hole is (part of the width, part of the height, size)."""
    def p(u, v):
        return (x + w * (u - 0.5) * 2, y + h * v + lean * (u - 0.5) * 2)
    c.polygon([p(0, 0), p(1, 0), p(1, 1), p(0, 1)], fill=tint(colour, fill), color=colour, width=1.0)
    c.polygon([p(1, 0), (p(1, 0)[0] + 0.1, p(1, 0)[1]), (p(1, 1)[0] + 0.1, p(1, 1)[1]), p(1, 1)], fill=tint(colour, 0.2), color=colour, width=0.7)
    for which, inside in ((holes, "white"), (patch, tint(CALM, 0.25))):
        for u, v, r in which:
            q = p(u, v)
            pts = []
            for i in range(24):
                t = 2 * math.pi * i / 24
                a, b = 0.72 * r * math.cos(t), r * math.sin(t)
                pts.append((q[0] + a, q[1] + b + lean / w * a))
            c.path(pts, closed=True, fill=inside, color=colour if inside == "white" else CALM, width=0.8)


def bubble(c, x, y, w, h, lines, tip, size="footnotesize", colour="ink", fill="white"):
    """A speech bubble with its middle at (x, y); tip is the mouth of the speaker."""
    side = -1 if tip[1] < y else 1
    b = y + side * h / 2
    u = min(max(tip[0], x - w / 2 + 0.35), x + w / 2 - 0.35)
    c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.16, fill=fill, color=colour, width=0.8)
    c.polygon([(u - 0.14, b - side * 0.03), (u + 0.14, b - side * 0.03), tip], fill=fill, color=None)
    c.path([(u - 0.14, b), tip, (u + 0.14, b)], color=colour, width=0.8)
    lines = [lines] if isinstance(lines, str) else lines
    words(c, x, y + (len(lines) - 1) * 0.19, lines, size=size, step=0.38)
