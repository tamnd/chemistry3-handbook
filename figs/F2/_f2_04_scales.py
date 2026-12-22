"""Shared by the figures of lab:wei-twelve-scales: twelve scales from a fixed seed, and two simulated readers of them."""

import random

from _f2_04 import WATER, tint

DRAW = random.Random(420)
# the kind of glass, the number of divisions drawn, the first value that the lowest line can have, the step, every so many lines a number
KINDS = [("cylinder", 5, 80, 1, 5), ("cylinder", 5, 14, 0.5, 2), ("cylinder", 5, 6.0, 0.2, 5), ("burette", 5, 3, 0.1, 5)]
TWELVE = []
for _i in range(12):
    _kind, _n, _base, _step, _every = KINDS[_i % 4]
    _first = _base + _step * DRAW.randrange(0, 40 if _kind == "burette" else 12)
    if _kind == "burette":
        _first += DRAW.choice((0, 10, 20, 30))
    _share = round(DRAW.uniform(1.0, 4.0), 2)                            # lines above the first one, and the part of a division
    TWELVE.append(("ABCDEFGHIJKL"[_i], _kind, round(_first, 1), _step, _every, _share))


def value(first, step, share):
    return first + step * share


def show(first, step, share):
    """The value to about a hundredth of a division, as the page prints it."""
    return f"{value(first, step, share):.{3 if step < 0.5 else 2}f}"


READERS = random.Random(77)


def reader(lean, spread):
    """Errors in tenths of a division, for a reader who writes whole tenths. A lean upward makes the number of a cylinder
    too large and the number of a burette too small, because a burette counts from above."""
    out = []
    for _, kind, _, _, _, share in TWELVE:
        push = -lean if kind == "burette" else lean
        out.append(round(10 * share + READERS.gauss(push, spread)) - 10 * share)
    return out


ONE, TWO = reader(0.0, 0.7), reader(2.0, 0.7)

PRINTED = ["83.02", "17.41", "6.858", "3.957", "90.99", "15.64", "8.076", "35.280", "86.82", "16.52", "7.294", "6.174"]     # in the text
assert [show(first, step, share) for _, _, first, step, _, share in TWELVE] == PRINTED


def draw(c, scales):
    """Six scales in two rows of three, each with its letter and its step beside it."""
    W, H, UNIT, N, R = 9.6, 9.7, 1.5, 5, 1.7
    c.view(0, 3 * W, 0, 2 * H)
    for i, (letter, kind, first, step, every, share) in enumerate(scales):
        x0, y0, down = W * (i % 3) + 4.3, H * (1 - i // 3) + 0.9, kind == "burette"

        def y(k, y0=y0, down=down):
            return y0 + UNIT * (N - k if down else k)
        top = [(x0 + x, y(share) + 0.7 * (abs(x) / R) ** 3) for x in [R * (2 * j / 30 - 1) for j in range(31)]]
        c.path([(x0 - R, y0 - 0.6), *top, (x0 + R, y0 - 0.6)], closed=True, color=None, fill=tint(WATER, 0.74))
        c.path(top, color=WATER, width=1.2)
        for x in (x0 - R, x0 + R):
            c.segment((x, y0 - 0.6), (x, y0 + 8.2), width=1.0)
        for k in range(N + 1):
            v = first + k * step
            long = abs(v / (step * every) - round(v / (step * every))) < 1e-6
            c.segment((x0 - R, y(k)), (x0 - R + (1.2 if long else 0.7), y(k)), width=0.8)
            if long:
                c.text((x0 - R, y(k)), f"{v:g}", pos="left", gap=3)
        c.text((x0 + R, y0 + 7.8), letter, pos="right", gap=8)
        c.text((x0 + R, y0 + 0.1), f"step {step:g} mL", pos="right", gap=4, color="muted")
