"""F5, Chapter 2, Section 2: numbers with about 16 digits, and the question if two of them are near."""

from fractions import Fraction

from _f5_02 import BAD, CHOSEN, FINE, GOOD, LOST, PAPER, RAW, STRUT, Axes, card, cross, lines, mass, math, page, parse, tick, tint, tt

from chb.figlib import FILL, FULL, figure

BLUE = "CuSO4·5H2O"


@figure("f5-02-gaps-between-numbers", size=(FULL, 1.95), kind="graph",
        alt="The numbers of a small machine with three binary digits after the first one, as strokes on a line from 1 to 16. From 1 to 2 there are eight steps of one eighth, from 2 to 4 eight steps of a quarter, from 4 to 8 eight steps of a half, "
            "and from 8 to 16 eight steps of one.")
def gaps(c):
    page(c, FULL, 1.95)
    x0, unit = 0.5, 0.82
    c.segment((x0, 2.6), (x0 + 15.3 * unit, 2.6), width=1.1)
    for e in range(4):
        colour = (CHOSEN, LOST)[e % 2]
        a, b = x0 + (2**e - 1) * unit, x0 + (2 ** (e + 1) - 1) * unit
        c.polygon([(a, 2.6), (b, 2.6), (b, 3.25), (a, 3.25)], fill=tint(colour, 0.85), color=None, layer=FILL)
        for k in range(8):
            x = x0 + ((1 + k / 8) * 2**e - 1) * unit
            c.segment((x, 2.6), (x, 3.25), color=colour, width=1.2)
        c.text((a, 2.25), STRUT + str(2**e))
        if e:
            c.text(((a + b) / 2, 3.7), STRUT + "steps of " + ("1/8", "1/4", "1/2", "1")[e], size=FINE, color=colour)
    c.text((x0 + 0.35, 4.35), STRUT + "steps of 1/8", size=FINE, color=CHOSEN)
    c.segment((x0 + 0.4, 4.1), (x0 + 0.4, 3.35), color=RAW, width=0.8)
    c.segment((x0 + 15 * unit, 2.6), (x0 + 15 * unit, 3.25), color=CHOSEN, width=1.2)
    c.text((x0 + 15 * unit, 2.25), STRUT + "16")
    assert (math.ulp(1.0), math.ulp(1000.0), math.ulp(1e16)) == (2.220446049250313e-16, 1.1368683772161603e-13, 2.0)
    c.text((0.3, 1.25), STRUT + "In your machine:", pos="right", gap=0)
    for x, a, b in ((3.7, "after 1", r"2.2\times10^{-16}"), (7.0, "after 1000", r"1.1\times10^{-13}"), (10.9, r"after 10\textsuperscript{16}", "2")):
        c.text((x, 1.25), STRUT + a, pos="right", gap=0, size=FINE)
        c.label((x, 0.65), b, pos="right", gap=0, size=FINE)
    c.text((0.3, 0.65), STRUT + "the next step is", pos="right", gap=0)


@figure("f5-02-tenth-in-binary", size=(FULL, 2.0), kind="drawing",
        alt="One tenth built from halves. The places are 1/2, 1/4, 1/8 and so on. The places 1/16, 1/32, 1/256, 1/512, 1/4096 and 1/8192 are taken, two taken and two left out without end. The sum so far is 0.0625, 0.09375, 0.09765625, 0.099609375, "
            "0.0998535 and 0.0999756, always a little less than 0.1.")
def tenth(c):
    page(c, FULL, 2.0)
    total, taken = Fraction(0), []
    for k in range(1, 14):
        x = 0.55 + 0.97 * (k - 1)
        take = total + Fraction(1, 2**k) <= Fraction(1, 10)
        if take:
            total += Fraction(1, 2**k)
            taken.append(k)
        c.polygon([(x - 0.42, 2.9), (x + 0.42, 2.9), (x + 0.42, 3.7), (x - 0.42, 3.7)], fill=tint(CHOSEN, 0.7) if take else "white", color="ink", width=0.9)
        c.text((x, 3.3), tt("1" if take else "0"))
        c.text((x, 4.1), STRUT + f"1/{2**k}", size=FINE)
        if take:
            c.text((x, 2.45 if len(taken) % 2 else 1.95), STRUT + f"{float(total):.7f}"[:9].rstrip("0"), size=FINE, color=CHOSEN)
            if len(taken) % 2 == 0:
                c.segment((x, 2.85), (x, 2.2), color=CHOSEN, width=0.7)
    assert taken == [4, 5, 8, 9, 12, 13] and total < Fraction(1, 10)
    c.text((0.13, 4.65), STRUT + "the place", pos="right", gap=0, size=FINE)
    c.text((1.6, 2.2), STRUT + "the sum so far", size=FINE, color=CHOSEN)
    lines(c, 0.13, 1.1, ["Two places are taken and two left out, and so on without end. The machine", "stops after 53 digits. What it keeps is near one tenth, but not one tenth."], size=FINE)


def errors(n):
    out, total = [], 0.0
    for k in range(1, n + 1):
        total = total + 0.1
        out.append((k, float(Fraction(total) - Fraction(k, 10))))
    return out


@figure("f5-02-add-a-tenth", size=(FULL, 2.4), kind="graph",
        alt="The distance from the true sum when 0.1 is added again and again, up to 1000 times. The curve first stays near zero, goes up to 0.64 times ten to the minus 12 and then runs down in straight pieces, to minus 1.4 times ten to the minus 12 after 1000 steps.")
def add_a_tenth(c):
    page(c, FULL, 2.4)
    pts = errors(1000)
    low, high = min(e for _, e in pts), max(e for _, e in pts)
    ax = Axes(c, (1.5, 1.2, 13.0, 5.4), (0, 1000), (-1.6, 0.8), xt=[(v, str(v)) for v in (0, 200, 400, 600, 800, 1000)], yt=[(v, w) for v, w in ((-1.5, "−1.5"), (-1, "−1"), (-0.5, "−0.5"), (0, "0"), (0.5, "0.5"))],
              xlabel="how many times 0.1 was added", ylabel=r"sum minus true sum, in units of 10\textsuperscript{−12}")
    assert -1.5e-12 < low and high < 0.7e-12, (low, high)
    c.segment(ax(0, 0), ax(1000, 0), color=RAW, width=0.9, dash="dashed")
    ax.line([(k, e * 1e12) for k, e in pts[::4]] + [(1000, pts[-1][1] * 1e12)])
    c.text((ax(860, 0)[0], ax(0, 0.17)[1]), STRUT + "the true sum", size=FINE, color=RAW)


ANSWERS = (("the same sum in another order", None, True), ("rounded on a label: 249.68", 249.68, True), ("two digits turned: 249.767", 249.767, False),
           ("one hydrogen lost: 248.669", mass({"Cu": 1, "S": 1, "O": 9, "H": 9}), False), ("one water lost: 231.662", mass(parse("CuSO4·4H2O")), False))


def shares():
    want = mass(parse(BLUE))
    first = 0.0
    for name, n in (("Cu", 1), ("S", 1), ("O", 9), ("H", 10)):
        for _ in range(n):
            first += {"H": 1.008, "O": 15.999, "S": 32.06, "Cu": 63.546}[name]
    return [max(abs((first if got is None else got) - 249.677) / 249.677, 1e-16) for _, got, _ in ANSWERS], want


@figure("f5-02-set-the-tolerance", size=(FULL, 2.75), kind="graph",
        alt="A line of shares from ten to the minus 16 to ten to the minus 1, with a tolerance at ten to the minus 4. Five answers for blue vitriol, 249.677. Left of the tolerance, near: the same sum in another order, and a label with 249.68. "
            "Right of it, not near: two digits that changed places, 249.767, one lost hydrogen, and one lost water.")
def tolerance(c):
    page(c, FULL, 2.75)
    dist, want = shares()
    assert f"{want:.3f}" == "249.677"
    ax = Axes(c, (5.6, 1.2, 12.9, 5.6), (-16, -1), (0, 5), xt=[(v, rf"10\textsuperscript{{−{-v}}}") for v in range(-16, 0, 3)], xlabel=r"distance as a share of the wanted number")
    c.polygon([ax(-16, 0), ax(-4, 0), ax(-4, 5), ax(-16, 5)], fill=tint(GOOD, 0.82), color=None, layer=FILL)
    c.segment(ax(-4, 0), ax(-4, 5), color=CHOSEN, width=2.2)
    c.text((ax(-4, 0)[0], 6.45), STRUT + r"the tolerance: 10\textsuperscript{−4}", color=CHOSEN)
    c.text((ax(-10, 0)[0], 5.9), STRUT + "near", color=GOOD)
    c.text((ax(-2.2, 0)[0], 5.9), STRUT + "not near", color=BAD)
    for k, ((words, _, good), d) in enumerate(zip(ANSWERS, dist, strict=True)):
        x, y = ax(max(math.log10(d), -15.4), 4.4 - 0.95 * k)
        assert (d <= 1e-4) == good
        (tick if good else cross)(c, x, y)
        c.segment((5.6, y), (x - 0.3, y), color=RAW, width=0.6)
        c.text((0.1, y), STRUT + words, pos="right", gap=0, size=FINE)


@figure("f5-02-share-or-size", size=(FULL, 2.3), kind="drawing",
        alt="A table with two pairs of numbers and two rules. Wanted 1.8 times ten to the minus 10, got 3.6 times ten to the minus 10, twice as much: the rule not more than ten to the minus 9 apart says near, which is wrong, and the rule not more than a "
            "millionth of the number says not near. Wanted 100000, got 100000.0000013: the first rule says not near, which is wrong, and the second says near.")
def share_or_size(c):
    page(c, FULL, 2.3)
    total = 0.0
    for _ in range(1000000):
        total = total + 0.1
    assert f"{total:.7f}" == "100000.0000013"
    for x, a in ((2.0, "wanted"), (4.9, "got"), (8.3, "a fixed size"), (11.8, "a share")):
        c.text((x, 5.4), STRUT + r"\textbf{" + a + "}")
    c.label((8.3, 4.85), r"|\mathrm{got}-\mathrm{want}|\le 10^{-9}", pos="center", size=FINE)
    c.label((11.8, 4.85), r"\le 10^{-6}\times|\mathrm{want}|", pos="center", size=FINE)
    c.segment((0.1, 4.5), (13.3, 4.5), width=0.9)
    rows = [(3.6, r"1.8\times10^{-10}", r"3.6\times10^{-10}", 1.8e-10, 3.6e-10, "twice too much"), (1.7, "100\\,000", "100\\,000.0000013", 1e5, total, "a million small steps")]
    for y, a, b, want, got, words in rows:
        c.label((2.0, y), a, pos="center")
        c.label((4.9, y), b, pos="center")
        c.text((3.4, y - 0.65), STRUT + words, size=FINE, color=RAW)
        truth = got < 2e5 and want > 1
        for x, near in ((8.3, abs(got - want) <= 1e-9), (11.8, abs(got - want) <= 1e-6 * want)):
            right = near == truth
            card(c, x - 1.45, y - 0.75, x + 1.45, y + 0.4, color=GOOD if right else BAD, width=1.1)
            c.text((x, y + 0.1), STRUT + ("near" if near else "not near"))
            c.text((x, y - 0.42), STRUT + ("a good answer" if right else "a wrong answer"), size=FINE, color=GOOD if right else BAD)
        c.segment((0.1, y - 0.98), (13.3, y - 0.98), width=0.5, color=RAW)


@figure("f5-02-whole-number-turns-over", size=(FULL, 2.6), kind="graph",
        alt="The product 1 times 2 and so on up to n, in a whole number of 64 bits, for n from 15 to 22, in units of ten to the 18. Up to 19 the points lie near zero, 20 is at 2.43, 21 is at minus 4.25 and 22 at minus 1.25. A dashed line at 9.22 is the "
            "largest number that fits. An arrow says that the true value of 21 is 51.")
def turns_over(c):
    page(c, FULL, 2.6)
    ax = Axes(c, (1.4, 1.2, 12.8, 6.0), (14.5, 22.8), (-10, 11), xt=[(n, str(n)) for n in range(15, 23)], yt=[(-5, "−5"), (0, "0"), (5, "5"), (10, "10")], xlabel=r"$n$",
              ylabel=r"the product 1 · 2 · 3 up to $n$, in units of 10\textsuperscript{18}")
    c.segment(ax(14.5, 0), ax(22.8, 0), color=RAW, width=0.8)
    for v in (9.223, -9.223):
        c.segment(ax(14.5, v), ax(22.8, v), color=LOST, width=1.2, dash="dashed")
    c.text((ax(14.7, 0)[0], ax(0, 8.0)[1]), STRUT + "the largest number that fits: 9.22", pos="right", gap=0, size=FINE, color=LOST)
    c.text((ax(14.7, 0)[0], ax(0, -8.0)[1]), STRUT + "the smallest one", pos="right", gap=0, size=FINE, color=LOST)
    for n in range(15, 23):
        true = math.factorial(n)
        kept = (true + 2**63) % 2**64 - 2**63
        good = kept == true
        assert good == (n <= 20)
        ax.dot(n, kept / 1e18, color=GOOD if good else BAD, r=0.09)
        if n >= 20:
            c.text((ax(n, 0)[0] + 0.2, ax(0, kept / 1e18)[1]), STRUT + f"{kept / 1e18:.2f}".replace("-", "−"), pos="right", gap=0, color=GOOD if good else BAD, size=FINE)
    assert round(math.factorial(21) / 1e18) == 51
    x = ax(21, 0)[0]
    c.arrow((x, ax(0, 1.0)[1]), (x, ax(0, 6.2)[1]), color=GOOD, width=1.2)
    c.text((x + 0.2, ax(0, 4.6)[1]), STRUT + "the true one: 51", pos="right", gap=0, size=FINE, color=GOOD)


@figure("f5-02-check-near", size=(FULL, 1.6), kind="drawing",
        alt="Check question with four pairs of numbers and the share one thousandth. A: got 18.02, want 18.015. B: got 0.0012, want 0.0010. C: got 96485, want 96500. D: got ten to the minus 9, want 0.")
def check(c):
    page(c, FULL, 1.6)
    c.text((6.7, 3.65), STRUT + "Are they near, with a share of one thousandth?")
    for k, (got, want) in enumerate(((r"18.02", "18.015"), ("0.0012", "0.0010"), ("96\\,485", "96\\,500"), ("10^{-9}", "0"))):
        x = 0.1 + 3.38 * k
        card(c, x, 0.3, x + 3.06, 3.0, fill=PAPER, r=0.06)
        c.text((x + 0.4, 2.45), STRUT + r"\textbf{" + "ABCD"[k] + "}")
        for y, a, b in ((1.75, "got", got), (0.95, "want", want)):
            c.text((x + 0.4, y), STRUT + a, pos="right", gap=0, color=RAW)
            c.label((x + 2.7, y), b, pos="left", gap=0)
    near = lambda got, want: abs(got - want) <= 1e-3 * abs(want)  # noqa: E731
    assert [near(18.02, 18.015), near(0.0012, 0.0010), near(96485, 96500), near(1e-9, 0)] == [True, False, True, False]
