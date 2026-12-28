"""P9, Chapter 14: the hundred excited chlorophylls and the hundred parts of energy as streams."""

from _p9_gma import (
    DONE,
    FULL,
    GLOW,
    GREY,
    HEAT,
    PRICE,
    SPIN,
    STORED,
    VALVE,
    K,
    bold,
    card,
    figure,
    leaf,
    page,
    shares,
    split,
    star,
    value,
    words,
)

COLOURS = "real"                         # a leaf is green


def fan(c, x0, y0, x1, x2, parts, scale, names=True, gap=0.34, size="normalsize", low=None):
    """A stream that parts into ways out, from the top down: (share, colour, words). The ends stand under each other with a gap."""
    whole = scale * sum(p[0] for p in parts) + gap * (len(parts) - 1)
    top = y0 + whole / 2 if low is None else low + whole
    ways = []
    for k, hue, _ in parts:
        ways.append((k, hue, top - scale * k / 2))
        top -= scale * k + gap
    split(c, x0, y0, x1, x2, ways, scale)
    if names:
        for (_, hue, text), (_, _, y) in zip(parts, ways, strict=True):
            words(c, x2 + 0.62, y, text, pos="right", color=hue, size=size)
    return [y for _, _, y in ways]


@figure("p9-14-two-bills", size=(FULL, 2.9), aspect="auto", kind="drawing",
        alt="Two streams from left to right. Above: 100 photons come in, a wide green stream of 85 works and a thin grey one of 15 is lost. Below: 100 parts of energy come in, a green stream of 29 is stored and a wide grey one of 71 becomes heat.")
def bills(c):
    """P9, Chapter 14, fig:gma-two-bills. Red light of 680 nm, 8/9.43 of the photons, 480 kJ of 9.43 mol of photons."""
    page(c, FULL, 2.9)
    work, kept = 100 * 8 / PRICE, 100 * STORED * 680 / (PRICE * K)
    assert (round(work), round(kept)) == (85, 29)
    fan(c, 0.3, 5.6, 4.4, 8.2, [(work, DONE, bold("85") + " do their work"), (100 - work, HEAT, bold("15") + " are lost")], 0.024)
    fan(c, 0.3, 1.8, 4.4, 8.2, [(kept, DONE, bold("29") + " are stored in sugar"), (100 - kept, HEAT, bold("71") + " become heat")], 0.024)
    words(c, 2.35, 5.6, bold("100 photons"))
    words(c, 2.35, 1.8, bold("100 parts of energy"))
    c.segment((0.3, 3.75), (13.1, 3.75), color=GREY, width=0.6)


@figure("p9-14-glow-in-a-tube-and-in-a-leaf", size=(FULL, 2.4), aspect="auto", kind="drawing",
        alt="Two streams of 100 excited chlorophylls. On the left a tube with ether: 32 glow and 68 go other ways. On the right a leaf at work: about 83 go to the traps, 3 to 4 glow, and the rest becomes heat.")
def tube(c):
    """P9, Chapter 14, fig:gma-tube-and-leaf. The leaf: traps 83, glow 3.5, heat the rest."""
    page(c, FULL, 2.4)
    a, b = 100 * value("yield of glow of chlorophyll a in ether"), 100 * value("share of the photons that open traps use, 44 plants")
    assert (round(a), round(b)) == (32, 83)
    fan(c, 0.3, 2.7, 2.0, 4.0, [(a, GLOW, bold("32") + " glow"), (100 - a, HEAT, bold("68") + " others")], 0.03)
    words(c, 1.15, 2.7, bold("100"))
    words(c, 3.1, 5.6, bold("in a tube with ether"))
    fan(c, 7.0, 2.7, 8.7, 10.6, [(b, DONE, bold("83") + " work"), (3.5, GLOW, bold("3 to 4") + " glow"), (100 - b - 3.5, HEAT, "rest: heat")], 0.03)
    words(c, 7.85, 2.7, bold("100"))
    words(c, 9.9, 5.6, bold("in a leaf at work"))
    c.segment((6.6, 0.4), (6.6, 5.8), color=GREY, width=0.6)
    words(c, 9.9, 0.35, "rounded", color=GREY)


def three(c, place, cases, names, low):
    """Three small fans beside each other. cases: a head, and the shares for work, valve, glow and heat."""
    for n, (title, parts) in enumerate(cases):
        x = 0.25 + n * place[1]
        fan(c, x, place[0], x + 0.65, x + 1.6, [(k, hue, text) for k, hue, text in parts if k], 0.03, names=names, gap=0.3)
        words(c, x + 1.75, low, bold(title))


@figure("p9-14-check-why-so-dark", size=(0.95 * FULL, 2.3), aspect="auto", kind="drawing",
        alt="Three leaves as streams of 100. Leaf A: 80 to the traps, 4 glow, 16 heat. Leaf B: 40 to the traps, 12 glow, 48 heat. Leaf C: 10 to the traps, 70 through the valve, 4 glow, 16 heat.")
def dark(c):
    """P9, Chapter 14, fig:gma-check-dark. Invented. Glow and ordinary heat are always as 1 to 4."""
    page(c, 0.95 * FULL, 2.3)
    cases = []
    for name, traps, valve in (("leaf A", 80, 0), ("leaf B", 40, 0), ("leaf C", 10, 70)):
        rest = 100 - traps - valve
        cases.append((name, [(traps, DONE, f"traps {traps}"), (valve, VALVE, f"valve {valve}"), (rest / 5, GLOW, f"glow {rest / 5:g}"), (0.8 * rest, HEAT, f"heat {0.8 * rest:g}")]))
    three(c, (2.5, 4.25), cases, True, 5.4)


@figure("p9-14-valve-for-heat", size=(FULL, 2.4), aspect="auto", kind="drawing",
        alt="A stream of 100 excited states of photosystem II parts into three. A thin green one to the traps, 12.5. A wide dark one through the valve as heat, 65. A grey one for ordinary heat and glow, 23.")
def valve(c):
    """P9, Chapter 14, fig:gma-valve. The house plant in strong light: traps 0.55, valve 2.85, ordinary losses 1."""
    page(c, FULL, 2.4)
    a, b, o = shares(0.55, 2.85)
    assert (round(a, 1), round(b), round(o)) == (12.5, 65, 23)
    fan(c, 0.3, 3.05, 4.2, 7.8, [(a, DONE, bold("12.5") + " move an electron"), (b, VALVE, bold("65") + " heat, by the valve"), (o, HEAT, bold("23") + " ordinary heat and glow")], 0.041, gap=0.45)
    words(c, 2.25, 3.35, bold("100 excited states"))
    words(c, 2.25, 2.8, "of photosystem II")


@figure("p9-14-check-noon", size=(0.95 * FULL, 2.2), aspect="auto", kind="drawing",
        alt="Three columns of streams, each from 100. First: traps 15, valve 60, others 25. Second: traps 75, others 25, no valve. Third: traps 57, valve 29, others 14.")
def noon(c):
    """P9, Chapter 14, fig:gma-check-noon. Invented: traps and valve 0.6 and 2.4, 3 and 0, 4 and 2, with ordinary losses of 1."""
    page(c, 0.95 * FULL, 2.2)
    cases = []
    for name, t, v in (("first", 0.6, 2.4), ("second", 3.0, 0.0), ("third", 4.0, 2.0)):
        a, b, o = shares(t, v)
        assert round(a) + round(b) + round(o) == 100
        cases.append((name, [(a, DONE, f"traps {a:.0f}"), (b, VALVE, f"valve {b:.0f}"), (o, HEAT, f"others {o:.0f}")]))
    three(c, (2.4, 4.25), cases, True, 5.15)


@figure("p9-14-problem-three-leaves", size=(FULL, 2.15), aspect="auto", kind="drawing",
        alt="Three leaves as streams of 100. Leaf A: traps 80, ordinary losses 20. Leaf B: traps 20, ordinary losses 80. Leaf C: traps 25, valve 60, ordinary losses 15.")
def leaves(c):
    """P9, Chapter 14, fig:gma-problem-leaves. Invented."""
    page(c, FULL, 2.15)
    cases = []
    for name, t, v, o in (("leaf A", 80, 0, 20), ("leaf B", 20, 0, 80), ("leaf C", 25, 60, 15)):
        assert t + v + o == 100
        cases.append((name, [(t, DONE, f"traps {t}"), (v, VALVE, f"valve {v}"), (o, HEAT, f"ordinary {o}")]))
    three(c, (2.3, 4.5), cases, True, 5.0)


@figure("p9-14-problem-noon-streams", size=(FULL, 2.4), aspect="auto", kind="drawing",
        alt="Three times of a day as streams of 100. Morning, light 100: traps 75, ordinary 25. Noon, light 1200: traps 12.5, valve 65, ordinary 22.5. Late afternoon, light 100: traps 50, valve 33, ordinary 17.")
def day(c):
    """P9, Chapter 14, fig:gma-problem-noon. Invented. Traps and valve: 3 and 0, 0.55 and 2.85, 3 and 2."""
    page(c, FULL, 2.4)
    cases = []
    for name, t, v in (("morning", 3.0, 0.0), ("noon", 0.55, 2.85), ("late afternoon", 3.0, 2.0)):
        a, b, o = shares(t, v)
        f = (lambda q: f"{q:.0f}") if name != "noon" else (lambda q: f"{round(2 * q) / 2:g}")
        cases.append((name, [(a, DONE, "traps " + f(a)), (b, VALVE, "valve " + f(b)), (o, HEAT, "ordinary " + f(o))]))
    three(c, (2.35, 4.5), cases, True, 5.7)
    for n, light in enumerate((100, 1200, 100)):
        words(c, 2.0 + 4.5 * n, 5.2, f"light {light}", color=GREY)


@figure("p9-14-summary-count-the-photons", size=(FULL, 3.0), aspect="auto", kind="drawing",
        alt="A leaf takes a hundred photons, and streams leave it to the right. Work, an electron moves, Chapter 8. Heat by the valve, this chapter. Ordinary heat, Chapter 2. A glow, Chapter 3. A change of spin, Chapter 4. A note says that weak light makes the first stream wide and strong light the second one.")
def summary(c):
    """P9, Chapter 14, fig:gma-summary. The widths are drawn."""
    page(c, FULL, 3.0)
    leaf(c, 1.75, 4.0, 1.5, 0.85)
    star(c, 1.75, 4.0, 0.2)
    words(c, 1.75, 5.35, bold("100 photons"))
    words(c, 1.75, 2.6, "taken one by one:")
    words(c, 1.75, 2.1, "Chapter 1")
    fan(c, 3.5, 4.0, 4.7, 7.0, [(45, DONE, bold("work:") + " an electron moves, Ch. 8"), (30, VALVE, bold("heat by the valve,") + " this chapter"), (15, HEAT, bold("ordinary heat,") + " Ch. 2"), (6, GLOW, bold("a glow,") + " Ch. 3"), (4, SPIN, bold("a change of spin,") + " Ch. 4")], 0.032, gap=0.5, low=1.75 + 0.1)
    card(c, 0.3, 0.15, 13.1, 1.35, color=GREY)
    words(c, 6.7, 1.0, "In weak light the first stream is wide, in strong light the second one.")
    words(c, 6.7, 0.5, "The widths are drawn.", color=GREY)
