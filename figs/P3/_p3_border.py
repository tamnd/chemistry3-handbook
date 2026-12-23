"""The border of a system for P3: a dashed line, arrows for what crosses it, and the account of the inside.

    s = border(c, 4, 3, 4.0, 2.6, name="the cup", stock=r"$\\Delta U = +300$ J")
    crossing(c, s, "left", "heat", 500, unit="J")            # in, because the number is positive
    crossing(c, s, "right", "work", -200, unit="J")          # out
    balance([500, -200], 300)                                # stops the program when the account is wrong

A positive amount enters and a negative one leaves, as in the sign rule of the volume. The canvas is in centimetres
(_p3.page).
"""

import math

from _p3 import GREY, HEAT, MATTER, STOCK, STRUT, WORK, tint

KIND = {"heat": (HEAT, "$q$"), "work": (WORK, "$w$"), "matter": (MATTER, "")}
WAY = {"left": (-1, 0), "right": (1, 0), "top": (0, 1), "bottom": (0, -1)}
BROAD = 0.34                               # the half width of the broadest arrow


def border(c, x, y, w, h, name="", stock="", fill=None, closed=False, round_=0.18):
    """A system with its middle at (x, y). name stands on the upper side and stock in the middle; stock is a line or a list of
    lines. closed gives a full line: nothing crosses. Gives (x, y, w, h) for `crossing`."""
    c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, round_, color=STOCK, width=1.4,
                   dash="solid" if closed else "dashed", fill=fill or tint(GREY, 0.95))
    if name:
        c.text((x - w / 2, y + h / 2), STRUT + name, pos="above right", color="mutedtext", gap=1.5)
    lines = [stock] if isinstance(stock, str) else list(stock)
    for k, t in enumerate(lines):
        if t:
            c.text((x, y + 0.45 * ((len(lines) - 1) / 2 - k)), t if t.startswith("$") else STRUT + t)
    return x, y, w, h


def amount(value, digits=0):
    """A number with its sign as it stands on an arrow, as $+300$ or $-1{,}200$."""
    s = f"{abs(value):,.{digits}f}"
    if abs(value) < 10000:
        s = s.replace(",", "")
    return ("-" if value < 0 else "+") + s.replace(",", "{,}")


def crossing(c, system, side, kind, value, unit="J", words=None, at=0.0, length=1.5, inside=0.45, full=None, digits=0):
    """An arrow through the border on one side ("left", "right", "top" or "bottom"). kind is "heat", "work" or "matter".
    A positive value enters and a negative one leaves. at moves the arrow along the side, from -1 to 1. full is the amount
    of the broadest arrow of the figure: then the width is in proportion. words stands in the place of the letter and the
    number. value may be 0 only with `blocked`."""
    if value == 0:
        raise ValueError("nothing crosses: use blocked")
    x, y, w, h = system
    ux, uy = WAY[side]
    colour, letter = KIND[kind]
    # a point of the border, and the outer and the inner end of the arrow
    bx = x + ux * w / 2 + (at * w / 2 if ux == 0 else 0)
    by = y + uy * h / 2 + (at * h / 2 if uy == 0 else 0)
    outer, inner = (bx + ux * length, by + uy * length), (bx - ux * inside, by - uy * inside)
    p, q = (outer, inner) if value > 0 else (inner, outer)
    half = 0.13 if full is None else max(0.035, BROAD * abs(value) / abs(full))
    if half > BROAD + 1e-9:
        raise ValueError("full is smaller than this amount")
    _broad(c, p, q, half, colour)
    t = words if words is not None else f"{letter} $= {amount(value, digits)}$ {unit}"
    m = (bx + ux * length, by + uy * length)
    if ux:                                     # over the arrow, from its outer end
        c.text((bx + ux * (length / 2 + 0.05), by + max(half * 1.7, 0.2)), STRUT + t, pos="above", color=colour, gap=1)
    else:
        c.text((m[0], m[1]), STRUT + t, pos="above" if uy > 0 else "below", color=colour, gap=2)
    return p, q


def _broad(c, p, q, half, colour):
    """An arrow with an area, from p to q."""
    d = math.hypot(q[0] - p[0], q[1] - p[1])
    u = ((q[0] - p[0]) / d, (q[1] - p[1]) / d)
    head, wide = max(0.3, 1.5 * half), max(0.2, 1.75 * half)
    if d <= head:
        raise ValueError("the arrow is too short for its head")
    out = [(0, half), (d - head, half), (d - head, wide), (d, 0), (d - head, -wide), (d - head, -half), (0, -half)]
    c.polygon([(p[0] + a * u[0] - b * u[1], p[1] + a * u[1] + b * u[0]) for a, b in out], fill=tint(colour, 0.35), color=colour,
              width=0.8)


def blocked(c, system, side, kind, at=0.0, length=1.1, words=None):
    """An arrow that stops at the border with a bar: this kind does not cross."""
    x, y, w, h = system
    ux, uy = WAY[side]
    colour, letter = KIND[kind]
    bx = x + ux * w / 2 + (at * w / 2 if ux == 0 else 0)
    by = y + uy * h / 2 + (at * h / 2 if uy == 0 else 0)
    a, b = (bx + ux * length, by + uy * length), (bx + ux * 0.12, by + uy * 0.12)
    c.arrow(a, b, color=colour, width=1.0, dash="dashed")
    c.segment((bx + ux * 0.1 - uy * 0.22, by + uy * 0.1 - ux * 0.22), (bx + ux * 0.1 + uy * 0.22, by + uy * 0.1 + ux * 0.22),
              color=colour, width=2.0)
    t = words if words is not None else ("$q = 0$" if kind == "heat" else "$w = 0$" if kind == "work" else "no matter")
    if ux:
        c.text((bx + ux * (length / 2 + 0.05), by + 0.12), STRUT + t, pos="above", color=colour, gap=1)
    else:
        c.text(a, STRUT + t, pos="above" if uy > 0 else "below", color=colour, gap=2)


def balance(crossed, change, tolerance=0.5):
    """Stops the program when the amounts that crossed do not add up to the change inside."""
    if abs(sum(crossed) - change) > tolerance:
        raise ValueError(f"the account does not close: {sum(crossed)} crossed and the change is {change}")


__all__ = ["amount", "balance", "blocked", "border", "crossing"]
