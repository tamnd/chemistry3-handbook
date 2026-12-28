"""P10, Chapter 4, Section 4.4: two hills and two mistakes, a cellar with a candle and with a lamp, the smallest rate against the time, five samples and a line."""

from _p10_04 import *


@figure("p10-04-two-hills-two-mistakes", size=(FULL, 3.1), aspect="auto", kind="graph",
        alt="Two hills of net counts for a background of 200 counts. The left one, without a source, has its top at 0, the right one, with a source of 68.5 clicks, has its top there and is a little wider. An upright line at 32.9 cuts five percent off the right end of the left hill, a false alarm, and five percent off the left end of the right hill, a miss.")
def hills(c):
    page(c, FULL, 3.1)
    b = 200
    first, second = lines(b)
    s0, s1 = math.sqrt(2 * b), math.sqrt(second + 2 * b)
    assert abs(simpson(lambda u: bell(u, 0, s0), first, first + 9 * s0) - 0.05) < 2e-4 and abs(simpson(lambda u: bell(u, second, s1), first - 9 * s1, first) - 0.05) < 2e-4
    at = plot(c, (0.9, 1.3, 12.5, 5.9), (-65, 145), (0, 0.0225), (-50, 0, 50, 100), (), "net count, in clicks", "", tick=lambda v: f"${v}$")
    under(c, at, lambda u: bell(u, 0, s0), first, 80, WRONG, share=0.45)
    under(c, at, lambda u: bell(u, second, s1), -20, first, SAMPLE, share=0.35)
    curve(c, at, lambda u: bell(u, 0, s0), -65, 90, colour=GREY, width=2.0)
    curve(c, at, lambda u: bell(u, second, s1), -20, 145, colour=SAMPLE, width=2.0)
    c.segment(at(first, 0), at(first, 0.0216), color="ink", width=1.8, layer=MARK)
    c.segment(at(second, 0), at(second, bell(second, second, s1)), color=SAMPLE, width=1.0, dash="dashed")
    x, y = at(first, 0.0216)
    words(c, x, y + 0.28, r"$L_\mathrm{C} = 33$")
    x, y = at(second, bell(second, second, s1))
    words(c, x, y + 0.3, r"$L_\mathrm{D} = 69$")
    words(c, *at(-42, 0.0165), "no source", colour="mutedtext")
    words(c, *at(107, 0.0165), "with a source", colour="mutedtext")
    x, y = at(first + 5, 0.0012)
    tx, ty = at(126, 0.0105)
    words(c, tx, ty, [r"false alarm: 5\,\%", "(red)"], colour=WRONG)
    c.path([(tx - 1.35, ty - 0.2), (x + 0.12, y + 0.12)], arrow="->", color=WRONG, width=1.2, layer=LABEL)
    x, y = at(first - 5, 0.0014)
    tx, ty = at(-48, 0.0068)
    words(c, tx, ty, [r"a miss: 5\,\%", "(orange)"], colour=SAMPLE)
    c.path([(tx + 0.95, ty - 0.1), (x - 0.1, y + 0.12)], arrow="->", color=SAMPLE, width=1.2, layer=LABEL)
    says(c, 12.75, 7.1, "computed for a background of 200 counts")


def oval(c, p, a, b, **kw):
    c.path([(p[0] + a * math.cos(2 * math.pi * k / 36), p[1] + b * math.sin(2 * math.pi * k / 36)) for k in range(36)], closed=True, **kw)


def cat(c, x, y, s, colour):
    """A sitting cat from behind, on the height y."""
    oval(c, (x, y + 0.42 * s), 0.34 * s, 0.44 * s, fill=colour, color=colour, width=0.6, layer=FILL)
    c.circle((x, y + 1.0 * s), 0.24 * s, fill=colour, color=colour, width=0.6, layer=FILL)
    for k in (-1, 1):
        c.polygon([(x + k * 0.22 * s, y + 1.05 * s), (x + k * 0.2 * s, y + 1.4 * s), (x + k * 0.04 * s, y + 1.2 * s)], fill=colour, color=colour, width=0.6, layer=FILL)
    c.path([(x + 0.3 * s, y + 0.1 * s), (x + 0.62 * s, y + 0.12 * s), (x + 0.7 * s, y + 0.42 * s)], color=colour, width=2.4 * s, layer=FILL)


@figure("p10-04-not-found-is-a-number", size=(FULL, 2.5), aspect="auto", kind="drawing",
        alt="The same cellar twice, with a cat in the far corner. Left, a candle at the door lights only a small circle, and the cat stays in the dark. Right, a lamp lights nearly the whole room, the cat is seen, and only something as small as a mouse could hide.")
def cellar(c):
    page(c, FULL, 2.5)
    for x0, far, light in ((0.4, False, "candle"), (6.9, True, "lamp")):
        x1, y0, y1 = x0 + 5.9, 1.35, 5.6
        rect(c, x0, y0, x1, y1, colour=LINE, width=1.2, fill="#4A5260", layer=BACK)
        if far:
            c.polygon([(x0 + 0.62, 2.62), (x0 + 1.4, y0 + 0.03), (x1 - 0.03, y0 + 0.03), (x1 - 0.03, y1 - 0.45)], fill="#F6E7B0", color=None, width=0, layer=BACK)
        else:
            c.circle((x0 + 0.95, y0 + 1.15), 1.05 - 0.13, fill="#F6E7B0", color=None, width=0, layer=BACK)
        cat(c, x1 - 1.0, y0 + 0.05, 0.95, "#5B4636" if far else "#39404C")
        if far:
            rect(c, x0 + 0.3, 2.4, x0 + 0.75, 2.85, colour=LINE, width=1.0, fill=SAMPLE, layer=MARK)
        else:
            rect(c, x0 + 0.86, y0 + 0.35, x0 + 1.04, y0 + 1.0, colour=LINE, width=0.8, fill="#ffffff", layer=MARK)
            oval(c, (x0 + 0.95, y0 + 1.22), 0.08, 0.17, fill="#F59E0B", color="#B45309", width=0.7, layer=MARK)
        words(c, (x0 + x1) / 2, 5.95, "with a " + light)
        words(c, (x0 + x1) / 2, 0.75, "a cat could still hide" if not far else "only a mouse could still hide")


@figure("p10-04-table-of-times", size=(FULL, 3.2), aspect="auto", kind="graph",
        alt="The smallest visible rate per minute against the time for each count, from 10 to 10,000 minutes, both axes in powers of ten. Three falling lines for backgrounds of 100, 2 and 0.05 per minute, the highest background on top. Dots on the middle line: 2.35 at 10 minutes, 0.69 at 100 and 0.21 at 1000.")
def times(c):
    page(c, FULL, 3.2)
    at = powers(c, (1.7, 1.3, 10.4, 6.8), (10, 1e4), (0.01, 100), [(1, "10"), (2, "100"), (3, "1000"), (4, "10,000")], [(-2, "0.01"), (-1, "0.1"), (0, "1"), (1, "10"), (2, "100")],
                "minutes for each of the two counts", "smallest visible rate, clicks per minute")

    def low(t, r):
        return lines(r * t)[1] / t

    for r, col, w in ((100, GREY, "100 per minute"), (2, COUNT, "2 per minute"), (0.05, SAMPLE, "0.05 per minute")):
        lo = 1.0
        c.path([at(10**(lo + 3 * k / 60), low(10**(lo + 3 * k / 60), r)) for k in range(61)], color=col, width=2.0)
        x, y = at(1e4, low(1e4, r))
        words(c, x + 0.15, y + (0.25 if r < 1 else 0), w, pos="right", gap=0, colour=col)
    words(c, 10.55, 6.85, "background:", pos="right", gap=0, colour="mutedtext")
    for t, v in ((10, 2.35), (100, 0.69), (1000, 0.21)):
        assert abs(low(t, 2) - v) < 0.006
        x, y = at(t, low(t, 2))
        dot(c, x, y, colour="ink")
        words(c, x + 0.1, y + 0.3, f"{v}", pos="right", gap=0)
    says(c, 12.9, 7.75, "computed")


@figure("p10-04-check-found-or-not", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Net counts of five samples with their doubts, invented: T 9, V minus 12, W 34, X 21 and Y 61 clicks. A dashed line lies at zero and a full line at 25, the first line.")
def found(c):
    page(c, FULL, 2.7)
    at = plot(c, (1.5, 0.95, 11.6, 5.8), (0, 5), (-40, 90), (), (-40, -20, 0, 20, 40, 60, 80), "", "net clicks in an hour", ytick=lambda v: f"${v}$")
    c.segment(at(0, 0), at(5, 0), color=GREY, width=1.0, dash="dashed")
    c.segment(at(0, lines(120)[0]), at(5, lines(120)[0]), color="ink", width=1.6)
    words(c, at(5, 0)[0] + 0.15, at(5, lines(120)[0])[1], r"$L_\mathrm{C} = 25$", pos="right", gap=0)
    for k, (w, v) in enumerate((("T", 9), ("V", -12), ("W", 34), ("X", 21), ("Y", 61))):
        doubt(c, at, k + 0.5, v, math.sqrt(v + 240), colour=COUNT, width=1.6)
        x, y = at(k + 0.5, v)
        ring(c, x, y, colour=COUNT, r=0.11)
        words(c, x + 0.2, y + {"W": 0.22, "X": -0.25}.get(w, 0), f"${v}$", pos="right", gap=0)
        words(c, x, 0.55, w)
    says(c, 12.75, 6.35, "invented")
