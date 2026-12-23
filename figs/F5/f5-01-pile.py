"""F5, Chapter 1, Section 3: the pile of lists, one plate for each bracket that is open."""

from _f5_01 import BAD, CHOSEN, FINE, GOOD, LOST, RAW, STRUT, card, cross, lines, mass, page, pile, row, steps, strip, tick, tint, tt

from chb.figlib import FULL, figure, table


@figure("f5-01-railway", size=(FULL, 2.7), kind="drawing",
        alt="The rules as a railway. The character comes from the left to a switch with three tracks. Capital letter: read the symbol and its number, put them on the top list. Opening "
            "bracket: put a new empty list on the pile. Closing bracket: read the number, take the top list off, and add it that many times to the list below. All three tracks lead back "
            "to the next character. At a dot or at the end the train leaves.")
def railway(c):
    page(c, FULL, 2.7)
    c.circle((1.3, 3.75), 0.42, color="ink", width=1.4, fill="white")
    c.text((1.3, 3.75), tt("?"), size="large")
    lines(c, 1.3, 4.85, ["the next", "character"], pos="center", size=FINE)
    tracks = ((5.6, "A", "symbol", ["Read the symbol and its number.", "Put them on the top list."], CHOSEN),
              (3.75, "(", "opens", ["Put a new, empty list", "on the pile."], GOOD),
              (1.9, ")", "closes", ["Read the number. Take the top list off,", "add it so many times to the one below."], LOST))
    for y, sign, _, words, colour in tracks:
        c.path([(1.8, 3.75), (2.5, 3.75), (3.1, y), (3.45, y)], color=colour, width=2.2)
        strip(c, 3.45, y - 0.36, sign, w=0.72, h=0.72, fills={0: tint(colour, 0.8)})
        c.segment((4.17, y), (4.6, y), color=colour, width=2.2)
        card(c, 4.6, y - 0.62, 11.9, y + 0.62, color=colour, width=1.2)
        lines(c, 4.85, y + 0.24, words)
        c.path([(11.9, y), (12.7, y)], color=colour, width=2.2)
    c.path([(12.7, 5.6), (12.7, 0.75), (0.35, 0.75), (0.35, 3.75), (0.85, 3.75)], color=RAW, width=2.2, arrow="->")
    c.text((6.5, 0.4), STRUT + "back to the next character; at a dot or at the end the train leaves", color=RAW)


def state(c, x, y, k, read, lists, width=2.7, step=0.78):
    c.text((x, y - 0.35), STRUT + (rf"{k}. " + (r"read \texttt{" + read + "}" if read else "nothing read yet")), size=FINE)
    pile(c, x, y, lists, width=width, step=step)


@figure("f5-01-pile-grows", size=(FULL, 2.55), kind="drawing",
        alt="The pile for Al2(SO4)3 in six pictures. Start: one empty list. Al2: aluminium 2. Opening bracket: an empty list on top. S: sulfur 1 on the top list. O4: oxygen 4 on it. Closing "
            "bracket with 3: one list again, with aluminium 2, sulfur 3, oxygen 12.")
def grows(c):
    page(c, FULL, 2.55)
    all_ = steps("Al2(SO4)3")
    assert len(all_) == 6 and all_[-1][1] == [{"Al": 2, "S": 3, "O": 12}]
    for k, (read, lists) in enumerate(all_):
        x, y = 2.25 + 4.5 * (k % 3), 4.1 - 3.25 * (k // 3)
        state(c, x, y, k + 1, read, lists, width=3.6)
        if k % 3 < 2:
            c.arrow((x + 1.98, y + 0.4), (x + 2.52, y + 0.4), color="muted", width=1.3)


@figure("f5-01-run-the-pile", size=(FULL, 1.95), kind="drawing",
        alt="The formula Ca(OH)2 as a strip. The first five characters are read, and the finger stands before the closing bracket. Beside it the pile has two lists: below calcium 1, on top oxygen 1 and hydrogen 1.")
def run(c):
    page(c, FULL, 1.95)
    mids = strip(c, 0.5, 2.3, "Ca(OH)2", w=0.95, h=0.95, fills={k: tint(CHOSEN, 0.8) for k in range(5)}, places=True)
    a = mids[4][0] + 0.475
    c.segment((a, 2.15), (a, 3.6), color=CHOSEN, width=2.4)
    c.text((a, 3.9), STRUT + "read up to here", color=CHOSEN)
    c.text((3.8, 1.2), STRUT + "Next: a closing bracket and a 2.")
    pile(c, 10.6, 1.4, steps("Ca(OH)2")[4][1], width=3.6, step=0.95)
    c.text((10.6, 3.75), STRUT + "the pile")


@figure("f5-01-last-atom-only", size=(FULL, 2.45), kind="drawing",
        alt="Two rules for the 2 behind the bracket of Ca(OH)2, with the masses as bars at one scale. Wrong: only the last atom, the hydrogen, is doubled, and the sum is 58.093 gram per mole. Right: "
            "the whole list is doubled, and the sum is 74.092. The bar of the wrong rule lacks one oxygen atom.")
def last_only(c):
    page(c, FULL, 2.45)
    k = 9.4 / 80
    rows = ((4.1, "The 2 counts for the last atom only.", (("Ca", 1), ("O", 1), ("H", 2)), "58.093", False),
            (1.35, "The 2 counts for the whole list.", (("Ca", 1), ("O", 2), ("H", 2)), "74.092", True))
    shade = {"Ca": "#D7DCE2", "O": tint("#C30503", 0.6), "H": "#F8FAFC"}
    for y, words, atoms, total, good in rows:
        colour = GOOD if good else BAD
        (tick if good else cross)(c, 0.45, y + 1.45)
        c.text((0.9, y + 1.45), STRUT + words, pos="right", gap=0, color=colour)
        x = 0.25
        assert f"{mass(dict(atoms)):.3f}" == total
        for s, n in atoms:
            for _ in range(n if s != "H" else 1):
                w = k * mass({s: n if s == "H" else 1})
                c.polygon([(x, y), (x + w, y), (x + w, y + 0.85), (x, y + 0.85)], fill=shade[s], color="ink", width=0.8)
                if s != "H":
                    c.label((x + w / 2, y + 0.42), rf"\mathrm{{{s}}}", pos="center")
                x += w
        c.text((x - 0.12, y - 0.3), STRUT + "two H", size=FINE)
        c.label((x + 0.25, y + 0.42), rf"{total}\ \mathrm{{g/mol}}", pos="right", gap=0, color=colour)
    c.path([(0.25, 0.6), (0.25, 0.45), (0.25 + 20 * k, 0.45), (0.25 + 20 * k, 0.6)], color=RAW, width=1.0)
    c.label((0.25 + 20 * k + 0.15, 0.5), r"20\ \mathrm{g/mol}", pos="right", gap=0, size=FINE, color=RAW)


@figure("f5-01-brackets-in-brackets", size=(FULL, 2.3), kind="drawing",
        alt="The formula ((CH3)3Si)2O as boxes in boxes. The inner box CH3 stands three times beside one Si in the outer box, and the outer box stands two times beside one O. That gives 6 carbon, 18 hydrogen, 2 silicon and 1 oxygen.")
def nested(c):
    page(c, FULL, 2.3)
    row(c, 6.73 - 6 * 0.19, 5.45, "((CH3)3Si)2O")
    for i in range(2):
        x0 = 0.15 + 5.35 * i
        card(c, x0, 1.5, x0 + 5.1, 4.8, color=CHOSEN, fill=tint(CHOSEN, 0.92), width=1.4)
        for j in range(3):
            x = x0 + 0.25 + 1.2 * j
            card(c, x, 2.4, x + 1.05, 3.8, color=GOOD, fill="white", width=1.3)
            c.label((x + 0.525, 3.1), r"\mathrm{CH_3}", pos="center")
        c.label((x0 + 4.4, 3.1), r"\mathrm{Si}", pos="center")
        c.text((x0 + 2.0, 4.3), STRUT + "inner list, three times", color=GOOD)
        c.text((x0 + 2.55, 1.9), STRUT + "outer list", color=CHOSEN)
    c.label((11.95, 3.1), r"\mathrm{O}", pos="center")
    got = steps("((CH3)3Si)2O")[-1][1][0]
    assert got == {"C": 6, "H": 18, "Si": 2, "O": 1} and f"{mass(got):.3f}" == "162.379"
    c.label((6.73, 0.75), r"\mathrm{C}\,6 \quad \mathrm{H}\,18 \quad \mathrm{Si}\,2 \quad \mathrm{O}\,1", pos="center")


@figure("f5-01-map-of-counts", size=(0.8 * FULL, 1.75), kind="drawing",
        alt="A map for Al2(SO4)3 as a table with two columns. Under Al stands 2, under S stands 3, under O stands 12. Three questions beside it: ask for O and get 12, ask for S and get 3, ask for Cu and get 0, because it is not in the map.")
def map_(c):
    w = 0.8 * FULL
    page(c, w, 1.75)
    atoms = steps("Al2(SO4)3")[-1][1][0]
    t = table.Table(c, [[rf"\texttt{{{s}}}", str(n)] for s, n in atoms.items()], head=["name", "number"], widths=[1.8, 1.8], height=0.72, at=(0.4, 3.75))
    t.tint(col=1)
    for k, (ask, get) in enumerate((("O", "12"), ("S", "3"), ("Cu", "0"))):
        y = 3.05 - 0.95 * k
        row(c, 5.1, y, f'atoms["{ask}"]')
        c.arrow((7.35, y), (8.1, y), color=RAW, width=1.3)
        c.text((8.55, y), STRUT + get, color=CHOSEN if get != "0" else LOST)
    c.text((9.0, 1.15), STRUT + "not there", pos="right", gap=0, size=FINE, color=LOST)


@figure("f5-01-check-pile", size=(FULL, 1.75), kind="drawing",
        alt="Check question. Four states of the pile for Mg(OH)2. A, after Mg: one list with magnesium 1. B, after the bracket: an empty list on top of it. C, after O: magnesium 1 and oxygen 1 "
            "on the lower list, and the upper one is empty. D, after H: magnesium 1 below, oxygen 1 and hydrogen 1 on top.")
def check(c):
    page(c, FULL, 1.75)
    shown = [("Mg", [{"Mg": 1}]), ("(", [{"Mg": 1}, {}]), ("O", [{"Mg": 1, "O": 1}, {}]), ("H", [{"Mg": 1}, {"O": 1, "H": 1}])]
    true = steps("Mg(OH)2")
    assert [a == b for a, b in zip(shown, true[1:], strict=False)] == [True, True, False, True]
    for k, (read, lists) in enumerate(shown):
        x = 1.72 + 3.36 * k
        c.text((x, 3.95), STRUT + r"\textbf{" + "ABCD"[k] + "}")
        pile(c, x, 1.35, lists, width=2.9, step=0.95)
        c.text((x, 0.75), STRUT + r"after \texttt{" + read + "}")
