"""I3, Chapter 12, Section 4 and the problems: wrong units, letters and windows. fig:zng-two-stories, fig:zng-grow, fig:zng-windows, fig:zng-bars,
fig:zng-lines, fig:zng-check-choice, fig:zng-strip, fig:zng-strip-of-twelve, fig:zng-unknown, fig:zng-unknown-answer. The shares are computed in _i3_12."""

import math

from _i3 import EMPTY, HYDROGEN, SHORE, bold, page, say
from _i3_12 import BAD, CHAIN, GOOD, bars, computed, grown, letters, shares, strokes

from chb.figlib import FULL, figure

HUES = {"mmmm": SHORE, "mmmr": GOOD, "mmrr": EMPTY, "mrrm": BAD, "mmrm+rmrr": HYDROGEN}


@figure("i3-12-one-error-two-stories", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="Two chains of eight units, each a stroke up or down. In both the fourth unit is wrong and points down. Above, the fifth and all later ones point up again, with the letters m m "
            "r r m m m. Below, all later ones point down, with the letters m m r m m m m.")
def stories(c):
    page(c, FULL, 2.6)
    for y, units, who, what in ((4.95, "uuuduuuu", "The rings decide.", "The next unit goes back."), (1.85, "uuuddddd", "The last unit decides.", "The next units follow.")):
        strokes(c, 0.9, y, units, step=0.95, high=0.6, wrong=(3,))
        say(c, 8.6, y + 0.25, bold(who), pos="right")
        say(c, 8.6, y - 0.3, what, pos="right")
    c.segment((0.4, 3.32), (13.1, 3.32), color="light", width=0.8)


@figure("i3-12-grow-a-chain-with-errors", size=(FULL, 2.5), aspect="auto", kind="drawing",
        alt="Two chains of 24 units with an error at units 6 and 19. Above, where the rings decide, two single strokes point down. Below, where the last unit decides, units 6 to 18 point down "
            "and from 19 on they point up again.")
def grow(c):
    page(c, FULL, 2.5)
    for y, rule, who in ((4.55, "site", "The rings decide."), (1.6, "end", "The last unit decides.")):
        units, wrong = grown(rule, 0.1)
        strokes(c, 0.75, y, units, step=0.52, high=0.5, wrong=wrong, size="footnotesize")
        say(c, 0.5, y + 1.2, bold(who), pos="right")
        w = letters(units)
        say(c, 12.95, y + 1.2, f"{w.count('m')} times $m$, {w.count('r')} times $r$", pos="left")


@figure("i3-12-derive-two-two-one", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="Left a chain of eleven units in which the sixth points down. Below it five windows, each five units long and moved by one unit: mmmr, mmrr, mrrm, mmrr, mmmr. Right a chain of ten "
            "units in which the last five point down. Below it four windows: mmmr, mmrm, mmrm, mmmr.")
def windows(c):
    page(c, FULL, 2.6)
    for x0, units, first, title in ((0.45, "uuuuuduuuuu", 1, "The rings decide."), (7.45, "uuuuuddddd", 1, "The last unit decides.")):
        step = 0.54
        say(c, x0 - 0.15, 6.2, bold(title), pos="right")
        xs = strokes(c, x0, 5.1, units, step=step, high=0.45, wrong=(5,), size="footnotesize")
        names = []
        for k in range(first, len(units) - 4):
            w = letters(units[k:k + 5])
            if "r" not in w:
                continue
            name = max((w, w[::-1]), key=lambda v: (v.startswith("mm"), v))
            name = "mmmr" if name in ("mmmr", "rmmm") else name
            y = 3.6 - 0.62 * len(names)
            c.rounded_rect(xs[k] - 0.2, y - 0.24, xs[k + 4] + 0.2, y + 0.24, 0.1, fill="white", color=HUES.get(name, HUES["mmrm+rmrr"]), width=1.5)
            say(c, (xs[k] + xs[k + 4]) / 2, y, f"${name}$", color=HUES.get(name, HUES["mmrm+rmrr"]))
            names.append(name)


@figure("i3-12-pentads-as-bars", size=(FULL, 2.55), aspect="auto", kind="graph",
        alt="Nine bars for each of two chains, in percent. Both have 65.9 or 65.6 of mmmm. Left, where the rings choose, mmmr and mmrr are 11.5 each and mrrm 5.7. Right, where the chain end "
            "chooses, mmmr and mmrm are 14.6 each, and mmrr and mrrm are near 1.")
def pentads(c):
    page(c, FULL, 2.55)
    rows = computed()
    for x, key, title in ((1.75, "A", "The rings chose."), (8.5, "B", "The chain end chose.")):
        say(c, x, 6.05, bold(title), pos="right")
        bars(c, x, 5.65, list(rows[key].items()), 0.055, h=0.57, hues=HUES)
    say(c, 6.75, 0.2, "shares in percent, computed", size="footnotesize", color="mutedtext")


PLACES = {"mmmm": 19.60, "mmmr": 19.355, "rmmr": 18.905, "mmrr": 18.73, "mmrm+rmrr": 18.61, "rrrr": 18.135, "mrrr": 17.93}


@figure("i3-12-lines-of-a-carbon-spectrum", size=(FULL, 2.95), aspect="auto", kind="spectrum",
        alt="Two spectra between 19.8 and 17.7 ppm, one above the other. Both have a line of mmmm at 19.6, cut off at the top, and a line of mmmr near 19.4. Above, where the rings chose, the next "
            "large line is mmrr at 18.7. Below, where the chain end chose, it is mmrm at 18.6.")
def spectrum(c):
    page(c, FULL, 2.95)
    rows = computed()

    def fx(ppm):
        return 0.6 + 12.4 * (19.8 - ppm) / 2.1

    for base, key, title in ((4.55, "A", "The rings chose."), (1.5, "B", "The chain end chose.")):
        pts = []
        for k in range(1401):
            ppm = 19.8 - 2.1 * k / 1400
            pts.append((fx(ppm), base + min(2.0, 0.115 * sum(rows[key][n] * math.exp(-((ppm - p) / 0.022) ** 2) for n, p in PLACES.items()))))
        c.path(pts, color=CHAIN, width=1.5)
        say(c, 13.0, base + 1.75, bold(title), pos="left")
        for n, p in PLACES.items():
            high = min(2.0, 0.115 * rows[key][n])
            if n == "mmmm":
                say(c, fx(p) - 0.4, base + 2.25, f"$mmmm$: {rows[key][n]:.0f}, cut off", pos="right", size="footnotesize")
            elif rows[key][n] > 3:
                say(c, fx(p), base + high + 0.25, f"${n.split('+')[0]}$", size="footnotesize")
    y = 1.1
    c.segment((fx(19.8), y), (fx(17.7), y), width=1.0)
    for k in range(5):
        p = 19.6 - 0.4 * k
        c.segment((fx(p), y), (fx(p), y - 0.09), width=0.8)
        say(c, fx(p), y - 0.32, f"{p:.1f}", size="footnotesize")
    say(c, 12.95, y - 0.32, "ppm", pos="left", size="footnotesize")
    say(c, 6.75, 0.25, "The source gives no place for $mrrm$ and $rmrm$. They are left out here.", size="footnotesize", color="mutedtext")


@figure("i3-12-check-who-made-the-choice", size=(FULL, 1.95), aspect="auto", kind="graph",
        alt="Five bars for each of three plastics, in percent, in the order mmmm, mmmr, mmrr, mrrm, mmrm with rmrr. A: 65.9, 11.5, 11.5, 5.7, 2.2. B: 65.6, 14.6, 1.6, 0.8, 14.8. C: 65.8, 13.1, "
            "6.6, 3.3, 8.5.")
def choice(c):
    page(c, FULL, 1.95)
    names = ("mmmm", "mmmr", "mmrr", "mrrm", "mmrm+rmrr")
    for k, values in enumerate(((65.9, 11.5, 11.5, 5.7, 2.2), (65.6, 14.6, 1.6, 0.8, 14.8), (65.8, 13.1, 6.6, 3.3, 8.5))):
        x = 1.75 + 4.5 * k
        say(c, x, 4.45, bold("ABC"[k]), pos="right")
        bars(c, x, 4.0, list(zip(names, values, strict=True)), 0.026, h=0.68)


@figure("i3-12-strip-of-paper-units", size=(FULL, 1.45), aspect="auto", kind="drawing",
        alt="A paper strip with nine strokes on a line. The fifth points down, the others up. Under the pairs of neighbours stand the letters m m m r r m m m.")
def strip(c):
    page(c, FULL, 1.45)
    c.polygon([(0.5, 0.45), (12.6, 0.45), (12.85, 1.0), (12.55, 1.6), (12.85, 2.2), (12.6, 2.8), (12.85, 3.3), (0.5, 3.3)], fill="#FFFBEB", color=SHORE, width=1.0)
    strokes(c, 1.6, 2.05, "uuuuduuuu", step=1.2, high=0.72)


@figure("i3-12-problem-strip-of-twelve", size=(FULL, 1.3), aspect="auto", kind="drawing",
        alt="A chain of twelve numbered units. Units 4, 9, 10, 11 and 12 point down, the others up.")
def twelve(c):
    page(c, FULL, 1.3)
    xs = strokes(c, 1.0, 1.95, "uuuduuuudddd", step=1.03, high=0.7, names=False)
    for k, x in enumerate(xs):
        say(c, x, 0.65, str(k + 1), size="footnotesize", color="mutedtext")


@figure("i3-12-problem-unknown-plastic", size=(4.2, 1.75), aspect="auto", kind="graph",
        alt="Five bars in percent. mmmm 52.8, mmmr 14.4, mmrr 14.4, mrrm 7.2, mmrm with rmrr 4.5.")
def unknown(c):
    page(c, 4.2, 1.75)
    found = shares(0.88, "site")
    names = ("mmmm", "mmmr", "mmrr", "mrrm", "mmrm+rmrr")
    bars(c, 2.2, 4.1, [(n, 100 * found[n]) for n in names], 0.13, h=0.74, thick=0.42)


@figure("i3-12-answer-unknown-plastic", size=(4.4, 1.3), aspect="auto", kind="drawing",
        alt="Eight units. The fourth points down, all others up. The letters are m m r r m m m.")
def answer(c):
    page(c, 4.4, 1.3)
    strokes(c, 1.6, 1.95, "uuuduuuu", step=1.15, high=0.65, wrong=(3,))
