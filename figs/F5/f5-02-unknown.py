"""F5, Chapter 2, Section 3: what you can test when nobody knows the answer."""

from _f5_02 import BAD, CHOSEN, FINE, GOOD, PAPER, RAW, STRUT, Axes, card, lines, math, page, parse, tick, tint, tt

from chb.figlib import FILL, FULL, figure
from chb.figlib import elements as el


def side(parts):
    total = {}
    for n, text in parts:
        for name, count in parse(text).items():
            total[name] = total.get(name, 0) + n * count
    return total


LEFT, RIGHT = [(1, "C3H8"), (4, "O2")], [(3, "CO2"), (4, "H2O")]


@figure("f5-02-atoms-in-atoms-out", size=(FULL, 2.5), kind="particles",
        alt="The atoms on both sides of C3H8 plus 4 O2 gives 3 CO2 plus 4 H2O, sorted in rows. Before: 3 carbon, 8 hydrogen, 8 oxygen. After: 3 carbon, 8 hydrogen, 10 oxygen. Two oxygen atoms on the right come from nowhere, so the coefficient of O2 is wrong.")
def atoms_in(c):
    page(c, FULL, 2.5)
    before, after = side(LEFT), side(RIGHT)
    assert before == {"C": 3, "H": 8, "O": 8} and after == {"C": 3, "O": 10, "H": 8}
    c.label((3.2, 5.7), r"\mathrm{C_3H_8 + 4\,O_2}", pos="center")
    c.arrow((5.75, 5.7), (7.25, 5.7), width=1.4)
    c.label((10.0, 5.7), r"\mathrm{3\,CO_2 + 4\,H_2O}", pos="center")
    c.segment((6.5, 0.3), (6.5, 5.1), color=RAW, width=0.8, dash="dashed")
    for k, name in enumerate(("C", "H", "O")):
        y = 4.25 - 1.45 * k
        for x0, atoms, other in ((0.95, before, after), (7.55, after, before)):
            for i in range(atoms[name]):
                x = x0 + 0.51 * i
                el.atom(c, (x, y), name, r=0.23, show="none")
                if i >= other[name]:
                    c.circle((x, y), 0.31, color=BAD, width=1.8)
            c.text((x0 - 0.3, y), STRUT + name, pos="left", gap=0)
            c.text((x0 - 0.23, y - 0.55), STRUT + str(atoms[name]), pos="right", gap=0, size=FINE, color=BAD if atoms[name] != other[name] else GOOD)
    c.text((10.9, 0.8), STRUT + "two atoms from nowhere", size=FINE, color=BAD)


@figure("f5-02-four-questions", size=(FULL, 2.55), kind="drawing",
        alt="Four cards with a question each. What must stay the same? The atoms before and after. What must change with the input, and how? Twice the formula has twice the mass. Where do I know the answer? Far on the acid side the share is 1. Is there a second way? Two programs that share no line.")
def four(c):
    page(c, FULL, 2.55)
    double = parse("(C2H5OH)2")
    assert double == {k: 2 * v for k, v in parse("C2H5OH").items()}
    cards = (("1", "What must stay the same?", ["The atoms before and after,", "the charge, the sum of shares."]),
             ("2", "What must change, and how?", ["(C2H5OH)2 has twice the mass", "of C2H5OH."]),
             ("3", "Where do I know the answer?", ["At the ends: far on the acid", "side the share is 1."]),
             ("4", "Is there a second way?", ["Two programs that share no", "line give one number."]))
    for k, (n, head, words) in enumerate(cards):
        x, y = 0.05 + 6.75 * (k % 2), 3.35 - 3.2 * (k // 2)
        card(c, x, y, x + 6.6, y + 2.95, color=CHOSEN, width=1.1)
        c.circle((x + 0.6, y + 2.35), 0.33, color=CHOSEN, width=1.2, fill=tint(CHOSEN, 0.85))
        c.text((x + 0.6, y + 2.35), STRUT + n)
        c.text((x + 1.15, y + 2.35), STRUT + r"\textbf{" + head + "}", pos="right", gap=0)
        lines(c, x + 0.35, y + 1.35, words, step=0.6)


PARTS = [40.078, 15.999, 15.999, 1.008, 1.008]


@figure("f5-02-order-does-not-matter", size=(FULL, 2.35), kind="drawing",
        alt="The masses of the five atoms of Ca(OH)2 added in two orders. From calcium on: 40.078, 56.077, 72.076, 73.084, 74.092. From hydrogen on: 1.008, 2.016, 18.015, 34.014, 74.09200000000001. The two last numbers differ in the last digit only.")
def order(c):
    page(c, FULL, 2.35)
    ends = []
    for k, (words, parts) in enumerate((("calcium first", PARTS), ("hydrogen first", PARTS[::-1]))):
        y, total = 4.55 - 2.35 * k, 0.0
        c.text((0.1, y + 0.75), STRUT + words, pos="right", gap=0, color=CHOSEN)
        for i, p in enumerate(parts):
            total = total + p
            x = 0.1 + 2.02 * i
            wide = 3.6 if i == 4 and k else 1.75
            card(c, x, y - 0.75, x + wide, y + 0.4, fill=PAPER, r=0.05)
            c.text((x + wide / 2, y + 0.12), tt(f"+ {p:.3f}"), size=FINE, color=RAW)
            words = repr(total) if i == 4 else f"{total:.3f}"
            c.text((x + wide / 2, y - 0.4), tt(words), size=FINE)
        ends.append(total)
    assert ends == [74.092, 74.09200000000001]
    c.text((0.1, 0.55), STRUT + r"Equal? No. Near, with a share of 10\textsuperscript{−12}? Yes.", pos="right", gap=0)
    tick(c, 8.7, 0.6)


def share(ph, pka=4.76):
    return 1 / (1 + 10 ** (ph - pka))


@figure("f5-02-limit-as-a-test", size=(FULL, 2.6), kind="graph",
        alt="The share of acetic acid that still has its proton, against pH from 0 to 10. The curve falls from 1 to 0. Four rings mark places where the answer is known without the program: 1 far on the left, one half at pH 4.76, one eleventh at pH 5.76, and 0 far on the right.")
def limit(c):
    page(c, FULL, 2.6)
    ax = Axes(c, (1.2, 1.2, 12.8, 5.8), (0, 10), (0, 1.1), xt=[(v, str(v)) for v in range(0, 11, 2)], yt=[(0, "0"), (0.5, "1/2"), (1, "1")], xlabel="pH", ylabel="the share that still has its proton")
    ax.line([(v / 20, share(v / 20)) for v in range(201)])
    for v, words, dx, dy in ((0.3, "1, far on the acid side", 0.1, -0.5), (4.76, "1/2, where pH is equal to p$K$", 0.3, 0.12), (5.76, "1/11, one unit further on", 0.2, 0.75), (9.7, "0, far on the other side", 0.1, 0.35)):
        x, y = ax(v, share(v))
        c.circle((x, y), 0.14, color=BAD, width=1.6)
        words = words.replace("p$K$", r"p$K_\mathrm{a}$")
        c.text((x + dx, y + dy), STRUT + words, pos="left" if v > 9 else "right", gap=0, size=FINE)
    assert abs(share(5.76) - 1 / 11) < 1e-12 and share(0.3) > 0.9999 and share(9.7) < 2e-5


@figure("f5-02-two-ways-one-number", size=(FULL, 2.1), kind="drawing",
        alt="What is left after 12 hours when half goes in 5 hours. The first way: halve 12 divided by 5 times, 0.5 to the power 2.4. The second way: k is ln 2 divided by 5 hours, 0.1386 per hour, and e to the minus k t. Both arrows meet at 0.189465.")
def two_ways(c):
    page(c, FULL, 2.1)
    first, second = 0.5 ** (12 / 5), math.exp(-math.log(2) * 12 / 5)
    assert f"{first:.6f}" == f"{second:.6f}" == "0.189465" and f"{math.log(2) / 5:.4f}" == "0.1386"
    card(c, 0.05, 1.7, 2.9, 3.6, fill=PAPER)
    lines(c, 0.3, 3.0, ["12 hours,", "half in 5 hours"], step=0.6, size=FINE)
    for y, head, a, b in ((4.2, "count the halvings", r"12/5 = 2.4", r"0.5^{2.4}"), (1.1, "use a rate", r"k = \ln 2/5 = 0.1386", r"\mathrm{e}^{-0.1386\times 12}")):
        card(c, 4.1, y - 0.85, 9.6, y + 0.85, color=CHOSEN, width=1.1)
        c.text((6.85, y + 0.42), STRUT + head, color=CHOSEN)
        c.label((5.75, y - 0.35), a, pos="center", size=FINE)
        c.label((8.35, y - 0.35), b, pos="center", size=FINE)
        c.arrow((2.95, 2.65 + 0.3 * (1 if y > 2 else -1)), (4.05, y), width=1.3)
        c.arrow((9.65, y), (10.75, 2.65 + 0.3 * (1 if y > 2 else -1)), width=1.3)
    card(c, 10.8, 1.9, 13.4, 3.4, color=GOOD, fill=tint(GOOD, 0.88), width=1.3)
    c.text((12.1, 2.65), tt("0.189465"))


@figure("f5-02-check-invariant", size=(FULL, 1.9), kind="drawing",
        alt="Check question. A small flask with 10 mL of a solution, 0.50 mol per litre, is filled up with water to 50 mL. Four things are offered: A the concentration, B the volume, C the amount of the dissolved substance, D the mass of the solution. Which one must stay the same in the program?")
def check(c):
    page(c, FULL, 1.9)
    for x, h, words, colour in ((0.9, 0.55, "10 mL, 0.50 mol/L", 0.35), (5.3, 2.0, "50 mL, ? mol/L", 0.75)):
        c.polygon([(x, 1.0), (x + 1.5, 1.0), (x + 1.5, 1.0 + h), (x, 1.0 + h)], fill=tint(CHOSEN, colour), color=None, layer=FILL)
        c.path([(x, 3.6), (x, 1.0), (x + 1.5, 1.0), (x + 1.5, 3.6)], width=1.4)
        c.text((x + 0.75, 0.45), STRUT + words, size=FINE)
    c.arrow((3.0, 2.2), (4.7, 2.2), width=1.6)
    c.text((3.85, 2.65), STRUT + "+ water", size=FINE)
    for k, words in enumerate(("the concentration", "the volume", "the amount of the substance", "the mass of the solution")):
        c.text((8.0, 3.95 - 0.95 * k), STRUT + r"\textbf{" + "ABCD"[k] + "}")
        c.text((8.45, 3.95 - 0.95 * k), STRUT + words, pos="right", gap=0)


@figure("f5-02-problem-mass-balance", size=(FULL, 2.4), kind="drawing",
        alt="A table for an equation: one permanganate ion with charge minus 1, one iron ion with charge plus 2 and eight hydrogen ions give one manganese ion with charge plus 2, one iron ion with charge plus 3 and four water molecules. Before and after stand Mn 1 and 1, O 4 and 4, H 8 and 8, Fe 1 and 1. The line of the charge has two empty boxes.")
def mass_balance(c):
    page(c, FULL, 2.4)
    c.label((6.7, 5.5), r"\mathrm{MnO_4^- + Fe^{2+} + 8\,H^+ \longrightarrow Mn^{2+} + Fe^{3+} + 4\,H_2O}", pos="center")
    for x, words in ((4.0, "before"), (7.2, "after"), (10.4, "equal?")):
        c.text((x, 4.7), STRUT + r"\textbf{" + words + "}")
    c.segment((1.0, 4.4), (12.2, 4.4), width=0.9)
    for k, (name, n) in enumerate((("Mn", 1), ("O", 4), ("H", 8), ("Fe", 1))):
        y = 4.0 - 0.65 * k
        c.text((1.9, y), STRUT + name)
        c.text((4.0, y), STRUT + str(n))
        c.text((7.2, y), STRUT + str(n))
        tick(c, 10.4, y)
    c.segment((1.0, 1.65), (12.2, 1.65), width=0.5, color=RAW)
    c.text((1.9, 1.0), STRUT + "charge")
    for x in (4.0, 7.2, 10.4):
        card(c, x - 0.7, 0.65, x + 0.7, 1.4, r=0.05)
    assert -1 + 2 + 8 == 9 and 2 + 3 == 5
