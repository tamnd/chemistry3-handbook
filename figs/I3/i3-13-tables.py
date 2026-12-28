"""I3, Chapter 13: tables, the line of years and the map of steps. fig:mts-runs, fig:mts-families, fig:mts-check-family, fig:mts-nobel, fig:mts-map,
fig:mts-summary."""

from _i3 import EDGE, GIFT, METAL, OTHER, SHORE, SOFT, bold, ce, page, say
from _i3_07 import rows as grid
from _i3_halves import HUE, carbene, pair, rows
from chb.figlib import FULL, figure, tint


@figure("i3-13-three-runs-of-chauvin", size=(FULL, 2.2), aspect="auto", kind="drawing",
        alt="A table of three runs. 7 minutes, tin: chains without a ring with 4, 5 and 6 carbon atoms 9.3, 58 and 8.8, chains with one ring and 9, 10 and 11 carbon atoms 4.5, 9.5 and 4.3. 14 minutes, tin: 18.7, 31.3, 17.7 and "
            "8.1, 18.1, 8.2. 24 hours, aluminium: only the sum of the three chains, 159, and 16.8, 36.8, 16.8.")
def runs(c):
    page(c, FULL, 2.2)
    data = {(r["run"], r["rings"]): r for r in rows()}
    three = lambda r: tuple(r[k] for k in ("lower", "middle", "upper"))
    cells = [("time", "beside W", *(ce(w) for w in ("C4", "C5", "C6", "C9", "C10", "C11")))]
    for run, time, helper in (("7 min", "7 minutes", "tin"), ("14 min", "14 minutes", "tin"), ("24 h", "24 hours", "aluminium")):
        start = three(data[run, "0"]) if (run, "0") in data else ("", "159 in all", "")
        cells.append((time, helper, *start, *three(data[run, "1"])))
    widths = (2.4, 2.3, 1.3, 1.5, 1.3, 1.45, 1.55, 1.46)
    x, y, h = 0.1, 4.55, 0.86
    at = [x]
    for w in widths:
        at.append(at[-1] + w)
    for a, b, words in ((at[2], at[5], "chains with no ring"), (at[5], at[8], "chains with one ring")):
        say(c, (a + b) / 2, 5.15, bold(words))
        c.segment((a + 0.15, 4.8), (b - 0.15, 4.8), color=EDGE, width=1.0)
    grid(c, x, y, widths, cells, h, tones={1: tint(GIFT, 0.88)})
    say(c, 0.1, 0.55, "The tinted run is the one that decides.", pos="right", color="mutedtext")


@figure("i3-13-two-families-compared", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="A table with two columns. Molybdenum: four neighbours and 14 electrons in the bottle, the first step is that the alkene sits down, it stands a gas that does nothing, and air, water and alcohols stop it. "
            "Ruthenium: five neighbours and 16 electrons, the first step is that a phosphine leaves, it stands air, water and alcohols, and free phosphine stops it. Both work with four neighbours "
            "and 14 electrons.")
def families(c):
    page(c, FULL, 2.6)
    cells = [("", "molybdenum", "ruthenium"),
             ("neighbours in the bottle", "4", "5"),
             ("electrons in the bottle", "14", "16"),
             ("first step", "the alkene sits down", "a phosphine leaves"),
             ("neighbours and electrons at work", "4 and 14", "4 and 14"),
             ("stands", "a gas that does nothing", "air, water, alcohols"),
             ("is stopped by", "air, water, alcohols", "free phosphine")]
    cells[0] = tuple(bold(w) if w else "" for w in cells[0])
    grid(c, 0.1, 6.4, (5.26, 4.0, 4.0), cells, 0.84, tones={4: tint(GIFT, 0.88)})


@figure("i3-13-check-molybdenum-or-ruthenium", size=(FULL, 1.75), aspect="auto", kind="drawing",
        alt="Four observations with two empty columns, molybdenum and ruthenium: goes on after a short time in air; slower with free phosphine; faster when two O-R pull more; four neighbours and 14 "
            "electrons in the bottle.")
def check(c):
    page(c, FULL, 1.75)
    cells = [("", bold("molybdenum"), bold("ruthenium")), ("1  goes on after a short time in air", "_", "_"), ("2  slower with free phosphine", "_", "_"),
             ("3  faster when two O−R pull more", "_", "_"), ("4  four neighbours and 14 electrons in the bottle", "_", "_")]
    grid(c, 0.1, 4.3, (7.66, 2.8, 2.8), cells, 0.82)


ABOVE = ((1957, "Eleuterio"), (1964, "Banks, Bailey"), (1971, "Chauvin"), (1980, "Schrock: Ta"), (1990, "Schrock: Mo, W"), (1992, "Grubbs: Ru"))
BELOW = ((1968, "Heck"), (1972, "Kumada, Tamao"), (1975, "Murahashi"), (1977, "Negishi"), (1978, "Stille"), (1979, "Suzuki"))


@figure("i3-13-nobel-2005-and-2010", size=(FULL, 3.1), aspect="auto", kind="story",
        alt="A line of years from 1955 to 2012. Above it the exchange of halves: Eleuterio 1957, Banks and Bailey 1964, Chauvin 1971, Schrock 1980 with tantalum and 1990 with molybdenum and "
            "tungsten, Grubbs 1992 with ruthenium, prize 2005. Below it the couplings: Heck 1968, Kumada and Tamao 1972, Murahashi 1975, Negishi 1977, Stille 1978, Suzuki 1979, prize 2010.")
def nobel(c):
    page(c, FULL, 3.1)
    X = lambda t: 0.45 + 12.3 * (t - 1955) / 57
    y = 4.35
    c.arrow((0.1, y), (13.36, y), color="ink", width=1.4)
    for t in range(1960, 2011, 10):
        c.segment((X(t), y - 0.1), (X(t), y + 0.1), color="ink", width=1.1)
        if t < 2010:
            say(c, X(t) + (0.4 if t == 1980 else 0), y - 0.36, str(t), size="small", color="mutedtext")
    up = (1.0, 1.75, 1.0, 1.75, 2.5, 1.0)
    for (t, who), h in zip(ABOVE, up, strict=True):
        c.segment((X(t), y), (X(t), y + h - 0.25), color=GIFT, width=1.0)
        c.circle((X(t), y), 0.09, fill=GIFT, color=GIFT, width=1.0)
        say(c, X(t) - {1957: 0.7, 1980: 0.45}.get(t, 0.08), y + h, f"{who} {t}", pos="right", color=GIFT)
    for k, (t, who) in enumerate(BELOW):
        low = y - 0.95 - 0.5 * k
        c.segment((X(t), y - (0.55 if t == 1968 else 0.1)), (X(t), low + 0.02), color=HUE["B"], width=1.0)
        c.circle((X(t), y), 0.09, fill=HUE["B"], color=HUE["B"], width=1.0)
        c.segment((X(t), low), (X(1981), low), color=HUE["B"], width=0.8)
        say(c, X(1981) + 0.12, low, f"{t}  {who}", pos="right", color=HUE["B"])
    for t, h, hue, words in ((2005, 1.0, GIFT, "prize 2005"), (2010, -1.2, HUE["B"], "prize 2010")):
        s = 1 if h > 0 else -1
        c.segment((X(t), y), (X(t), y + h - 0.25 * s), color=hue, width=2.2)
        c.circle((X(t), y), 0.14, fill=hue, color=hue, width=1.0)
        say(c, 12.95, y + h, bold(words), pos="left", color=hue)
    say(c, 0.1, 7.4, bold("exchange of halves"), pos="right", color=GIFT)
    say(c, 0.1, 0.55, bold("couplings"), pos="right", color=HUE["B"])


COLUMNS = (("oxidative", "addition"), ("trans-", "metalation"), ("insertion", ""), ("beta", "elimination"), ("reductive", "elimination"), ("square closes", "and opens"))
MAP = (("hydrogenation", "101010"), ("Heck reaction", "101100"), ("cross-coupling", "110010"), ("olefin metathesis", "000001"))


@figure("i3-13-map-of-named-steps", size=(FULL, 2.1), aspect="auto", kind="drawing",
        alt="Four reactions against six steps. Hydrogenation: oxidative addition, insertion, reductive elimination. Heck reaction: oxidative addition, insertion, beta elimination. Cross-coupling: "
            "oxidative addition, transmetalation, reductive elimination. Olefin metathesis: closing and opening a square, and nothing else.")
def named(c):
    page(c, FULL, 2.1)
    X = lambda k: 3.65 + 1.76 * k
    for k, (a, b) in enumerate(COLUMNS):
        say(c, X(k), 5.0 if b else 4.8, a, size="small")
        if b:
            say(c, X(k), 4.6, b, size="small")
    c.segment((0.1, 4.25), (13.36, 4.25), color=EDGE, width=1.0)
    for r, (name, has) in enumerate(MAP):
        y = 3.72 - 0.98 * r
        say(c, 0.15, y, name, pos="right")
        assert len(has) == len(COLUMNS)
        for k, one in enumerate(has):
            c.circle((X(k), y), 0.19, fill=GIFT if one == "1" else "white", color=GIFT if one == "1" else SHORE, width=1.3)
        c.segment((0.1, y - 0.49), (13.36, y - 0.49), color="light", width=0.7)


@figure("i3-13-summary-halves", size=(FULL, 3.4), aspect="auto", kind="mechanism",
        alt="Four rows. Bars 25, 52, 23 after seven minutes: the halves travel one by one, Section 1. A methyl group on the metal ends as a half of propene: the metal carries a half, Section 2. Free "
            "phosphine makes the ruthenium catalyst slower: a door has to open first, Section 3. A mixture that stops at 50 percent: chance and no force, Section 4.")
def summary(c):
    page(c, FULL, 3.4)
    say(c, 2.2, 8.25, bold("what was seen"))
    say(c, 8.0, 8.25, bold("what it says about the path"))
    say(c, 12.4, 8.25, bold("section"))
    first = next(r for r in rows() if r["run"] == "7 min" and r["rings"] == "1")
    amounts = [float(first[k]) for k in ("lower", "middle", "upper")]
    share = [100 * a / sum(amounts) for a in amounts]
    for k in range(4):
        y = 7.0 - 1.95 * k
        c.rounded_rect(0.1, y - 0.88, 13.36, y + 0.88, 0.12, color=SHORE, width=0.9, fill="white" if k % 2 else SOFT)
        c.arrow((4.55, y), (5.25, y), color=SHORE, width=1.3)
        say(c, 12.4, y, str((1, 2, 3, 4)[k]), size="large", color=METAL)
        if k == 0:
            for x, s, hue in zip((1.1, 1.75, 2.4), share, (GIFT, HUE["R"], HUE["B"]), strict=True):
                h = 0.022 * s
                c.polygon([(x - 0.22, y - 0.65), (x + 0.22, y - 0.65), (x + 0.22, y - 0.65 + h), (x - 0.22, y - 0.65 + h)], fill=tint(hue, 0.45), color=hue, width=1.1)
            say(c, 2.8, y + 0.2, "early: near", pos="right")
            say(c, 2.8, y - 0.22, "1 : 2 : 1", pos="right")
            pair(c, (5.95, y), (6.95, y), "A", "B", 0, r=0.3)
            c.segment((6.45, y - 0.55), (6.45, y + 0.55), color=OTHER, width=1.3, dash="dashed")
            say(c, 7.55, y, "the halves travel one by one", pos="right")
        elif k == 1:
            say(c, 0.4, y + 0.22, ce("CH3") + " on the metal,", pos="right")
            say(c, 0.4, y - 0.22, ce("=CH2") + " in the first propene", pos="right")
            carbene(c, (6.45, y), "A", upright=False, r=0.3)
            say(c, 7.55, y, "the metal holds one half", pos="right")
        elif k == 2:
            say(c, 0.4, y + 0.22, "more free phosphine,", pos="right")
            say(c, 0.4, y - 0.22, "slower exchange", pos="right")
            say(c, 6.45, y, "16 to 14")
            say(c, 7.55, y, "a door has to open first", pos="right")
        else:
            say(c, 0.4, y + 0.22, "it stops with one half", pos="right")
            say(c, 0.4, y - 0.22, "of the propene used", pos="right")
            say(c, 6.45, y, ce("K") + r" $= \frac{1}{4}$")
            say(c, 7.55, y, "counting, and no push", pos="right")


