"""I1, Chapter 14, the opening, Section 14.4 and the summary. The phone, eight questions, three sentences, the line of time, three cards, the door to I2, three questions."""

from _i1_14 import BLUE, BROWN, FULL, GOLD, GREEN, GREY, INK, MARK, RED, UNDER, VIOLET, WRONG, box, card, dot, label, lines, main_groups, math, np, page, tag, text, tint

from chb.figlib import figure


@figure("i1-14-opening-phone-in-parts", size=(FULL, 3.4), kind="drawing",
        alt="Five parts of a phone side by side: the glass with Si, O and K, the layer of the display with In and Sn, the lamp behind it with Ga, the board with chips and radio with Si, As and Sn, and the battery with Li and C.")
def phone(c):
    page(c, FULL, 3.4)
    w, h, y = 2.15, 4.3, 3.2
    parts = (("glass", "#E4F1FA", ("Si", "O", "K")), ("display", "#CFD9F5", ("In", "Sn")), ("lamps", "#FBF3C9", ("Ga",)), ("board", "#CFE3C8", ("Si", "As", "Sn")), ("battery", "#D9DDE3", ("Li", "C")))
    for i, (name, fill, who) in enumerate(parts):
        x = 0.25 + 2.7 * i
        c.rounded_rect(x, y, x + w, y + h, 0.25, color="ink", fill=fill, width=1.2)
        if name == "glass":
            for d in (0, 0.35):
                c.segment((x + 0.35 + d, y + 2.7), (x + 1.2 + d, y + 3.8), color="white", width=3)
        elif name == "display":
            for a in range(6):
                for b in range(11):
                    box(c, x + 0.2 + 0.3 * a, y + 0.45 + 0.32 * b, x + 0.42 + 0.3 * a, y + 0.67 + 0.32 * b, None, (RED, GREEN, BLUE)[(a + b) % 3], 0)
        elif name == "lamps":
            for a in range(3):
                for b in range(6):
                    c.circle((x + 0.45 + 0.63 * a, y + 0.6 + 0.62 * b), 0.12, color="ink", fill=GOLD, width=0.6)
        elif name == "board":
            for a, b, p, q in ((0.35, 2.7, 1.25, 3.7), (1.45, 2.95, 1.85, 3.55), (0.35, 1.3, 0.95, 2.1), (1.2, 1.1, 1.85, 2.3)):
                box(c, x + a, y + b, x + p, y + q, "ink", "#3F4A56", 0.8)
            for a, b, p, q in ((0.8, 2.1, 0.8, 2.7), (1.25, 3.2, 1.45, 3.2), (0.95, 1.7, 1.2, 1.7), (1.6, 2.3, 1.6, 2.95), (0.65, 0.4, 0.65, 1.3)):
                c.segment((x + a, y + b), (x + p, y + q), color=GREEN, width=1.6)
        else:
            c.rounded_rect(x + 0.25, y + 0.35, x + w - 0.25, y + h - 0.45, 0.15, color="ink", fill="#3F4A56", width=0.8)
            text(c, x + 0.7, y + 3.3, "$+$", "white")
            text(c, x + 1.45, y + 3.3, "$-$", "white")
        text(c, x + w / 2, y + h + 0.45, rf"\strut {name}")
        n = len(who)
        for k, s in enumerate(who):
            tag(c, x + w / 2 + 0.72 * (k - (n - 1) / 2), 2.45, s, BLUE, 0.32)
    for i, words in enumerate((("hard, and one", "can see through"), ("current and", "light pass"), ("light behind", "the picture"), ("chips, radio", "and solder"), ("Li goes there", "and back"))):
        lines(c, 0.25 + 2.7 * i + w / 2, 1.55, *words, pos="center", color="muted")


ASK = ((BLUE, "why this formula?", ("Na", "Ca")), (MARK, "why does it dissolve, or not?", ("Cl",)), (BROWN, "why a gas, why a rock?", ("C", "Si")), (GREY, "which oxidation number lasts?", ("Sn", "Pb")),
       (GREEN, "what do too few electrons do?", ("B",)), (RED, "why a strong acid, why a weak one?", ("Br", "I")), ("#9A7400", "why is the first one odd?", ("Li", "Be", "N", "O", "F")),
       (VIOLET, "why does it do nothing?", ("Xe",)))


@figure("i1-14-eight-questions-one-table", size=(FULL, 2.7), kind="periodic-table",
        alt="The main groups with coloured squares, and eight questions beside them in the same colours. 1 formula: Na, Ca. 2 dissolving: Cl. 3 gas or rock: C, Si. 4 oxidation number: Sn, Pb. 5 too few electrons: B. 6 acids: Br, I. "
            "7 the first in a group: Li, Be, N, O, F. 8 doing nothing: Xe.")
def eight(c):
    page(c, FULL, 2.7)
    paint = {s: (col, tint(col, 0.7)) for col, _, who in ASK for s in who}
    main_groups(c, 0.2, 6.2, 0.78, 0.94, paint)
    for i, (col, words, _) in enumerate(ASK):
        y = 6.1 - 0.72 * i
        box(c, 7.2, y - 0.24, 7.68, y + 0.24, col, tint(col, 0.7), 1.0)
        text(c, 7.44, y, str(i + 1), col)
        label(c, 7.9, y, rf"\strut {words}", "ink")


THREE = (("Li", BLUE, ("Its ion is small, so it holds its water firmly.", r"In air it forms $\mathrm{Li_2O}$, since small ions fit well together.",
                       "A battery takes it, because its atom is so light.")),
         ("Si", BROWN, ("Larger than carbon, so a second bond with oxygen is weak.", r"$\mathrm{SiO_2}$ is a solid, since each atom makes four single bonds.",
                        "It holds oxygen firmly, so a quarter of the rock is silicon.")),
         ("Cl", GREEN, (r"One electron is missing in its shell, so $\mathrm{Cl^-}$ forms easily.", r"$\mathrm{HClO_4}$ is stronger than HClO, as its charge is spread wider.",
                        "Its ion fits into few crystals, so it stays long in the sea.")))


@figure("i1-14-map-of-the-volume", size=(FULL, 2.55), kind="periodic-table",
        alt="Three cards with the squares of lithium, silicon and chlorine. Each card has a sentence about the atom, one about a substance and one about the world, each with its reason.")
def volume_map(c):
    page(c, FULL, 2.55)
    for i, (s, col, said) in enumerate(THREE):
        y = 6.35 - 2.12 * i
        card(c, 0.05, y - 1.95, 13.4, y, col, "white", width=1.1)
        tag(c, 0.85, y - 0.97, s, col, 0.5)
        for k, (name, words) in enumerate(zip(("atom", "substance", "world"), said)):
            v = y - 0.42 - 0.56 * k
            label(c, 1.7, v, rf"\strut {name}", col)
            label(c, 3.4, v, rf"\strut {words}", "ink")


# the year that the figure uses, from the list of the encyclopedia: the first sample for the metals, the first notice for the gases of the air and for the radioactive ones
FOUND = {"P": 1669, "H": 1766, "O": 1771, "N": 1772, "Cl": 1774, "Te": 1782, "Na": 1807, "K": 1807, "Mg": 1808, "Ca": 1808, "Sr": 1808, "Ba": 1808, "B": 1809, "I": 1811, "Li": 1817, "Se": 1817, "Si": 1823,
         "Al": 1825, "Br": 1825, "Be": 1828, "Cs": 1860, "Rb": 1861, "Tl": 1861, "In": 1863, "He": 1868, "Ga": 1875, "Ge": 1886, "F": 1886, "Ar": 1894, "Kr": 1898, "Ne": 1898, "Xe": 1898, "Po": 1898,
         "Ra": 1898, "Rn": 1899, "Fr": 1939, "At": 1940}


@figure("i1-14-time-line-of-main-groups", size=(FULL, 2.5), kind="graph",
        alt="A line of time from 1660 to 1970 in steps of ten years, with a pile of element symbols on each step. Phosphorus stands by itself at 1669. Piles stand at 1770 with O, N and Cl, at 1800 with Na, K, Mg, Ca, Sr, Ba and B, "
            "at 1860 with Cs, Rb, Tl, In and He, and at 1890 with seven gases and radioactive elements. Francium and astatine come around 1940. In 1962 comes the first compound of xenon.")
def time_line(c):
    page(c, FULL, 2.5)
    x0, w, base, h = 0.25, 0.415, 1.05, 0.5
    c.arrow((0.05, base - 0.08), (13.4, base - 0.08), color="ink", width=1.2)
    for year in range(1700, 1951, 50):
        x = x0 + w * (year - 1660) / 10
        c.segment((x, base - 0.18), (x, base - 0.02), color="ink", width=1.0)
        label(c, x, base - 0.45, str(year), "ink", "center")
    high = {}
    tool = {1800: BLUE, 1860: RED}
    for s, year in FOUND.items():
        d = year // 10 * 10
        n = high.get(d, 0)
        high[d] = n + 1
        x, y = x0 + w * ((d - 1660) / 10 + 0.5), base + h * (n + 0.5)
        now = (d == 1800 and s != "B") or (d == 1860 and s in ("Cs", "Rb", "Tl", "In", "He"))
        col = tool[d] if now else INK
        box(c, x - 0.19, y - 0.22, x + 0.19, y + 0.22, col if now else "muted", tint(tool[d], 0.8) if now else "white", 0.7)
        label(c, x, y, s, col, "center", size="scriptsize")
    at = lambda year: x0 + w * ((year - 1660) / 10 + 0.5)
    label(c, at(1660) - 0.2, base + 0.85, "Brand", "muted")
    label(c, at(1800), base + h * high[1800] + 0.3, "a current", BLUE, "center")
    label(c, at(1860) + 0.2, base + h * high[1860] + 0.3, "colours of light", RED, "left")
    label(c, at(1890), base + h * high[1890] + 0.3, "cold air and rays", "muted", "center")
    label(c, at(1930), base + h * high[1930] + 0.3, "Perey", "muted", "center")
    dot(c, (at(1960), base + 0.25), VIOLET, 0.14)
    label(c, 13.4, base + 1.55, "1962", VIOLET, "left")
    label(c, 13.4, base + 1.13, "xenon reacts", VIOLET, "left")
    text(c, 0.05, 5.9, "main groups only; sulfur, carbon, tin, lead and some others are older than the line", "muted", "right", size="footnotesize")


CARDS = (("Na", BLUE, (("It has one outer", "electron."), ("Its salt is made of", "molecules NaCl."), ("Rivers carry its ion", "to the sea."))),
         ("P", VIOLET, (("It has room for more", "than four neighbours."), (r"In $\mathrm{H_3PO_4}$ all three H", "stand on oxygens."), ("It comes back from the", "sea through the air."))),
         ("Ga", BROWN, (("Its atom has three", "outer electrons."), ("Blue lamps are built", "on its nitride, GaN."), ("It has mines", "of its own."))))


@figure("i1-14-check-three-true-things", size=(5.03, 2.6), kind="drawing",
        alt="Three cards. Sodium: one outer electron; its salt is made of molecules NaCl; rivers carry its ion to the sea. Phosphorus: room for more than four neighbours; three hydrogens stand on oxygens in H3PO4; "
            "it comes back from the sea through the air. Gallium: three outer electrons; blue lamps are built on its nitride, GaN; it has mines of its own.")
def three_cards(c):
    page(c, 5.03, 2.6)
    for i, (s, col, said) in enumerate(CARDS):
        x = 0.05 + 4.27 * i
        card(c, x, 0.15, x + 4.12, 6.4, col, "white", width=1.1)
        tag(c, x + 2.06, 5.75, s, col, 0.42)
        for k, words in enumerate(said):
            y = 4.75 - 1.6 * k
            text(c, x + 0.3, y - 0.22, str(k + 1), col)
            lines(c, x + 0.65, y, *(rf"\strut {t}" for t in words), step=0.44)


# colours of a few ions of the middle of the table in water: a sketch
HUES = ("#E9E4F2", "#C9B6E4", "#7FA7D9", "#8FB98A", "#D9A7C0", "#E0C060", "#E3879B", "#7CC48A", "#5FA8E6", "#F2F4F7")
SIGNS = ("Sc", "Ti", "V", "Cr", "Mn", "Fe", "Co", "Ni", "Cu", "Zn")


@figure("i1-14-last-page", size=(5.03, 2.5), kind="periodic-table",
        alt="The main groups in white with a gap in the middle. In the gap stands an open door, and behind it ten squares from scandium to zinc in many colours.")
def last_page(c):
    page(c, 5.03, 2.5)
    w, h, top = 0.72, 0.72, 5.3
    for i in range(4):
        for j in range(2):
            box(c, 0.3 + w * j, top - h * (i + 1), 0.3 + w * (j + 1), top - h * i, "muted", "white", 0.6)
        for j in range(6):
            box(c, 8.15 + w * j, top - h * (i + 1), 8.15 + w * (j + 1), top - h * i, "muted", "white", 0.6)
    for x, name in ((1.02, "groups 1 and 2"), (10.3, "groups 13 to 18")):
        label(c, x, 1.85, name, "muted", "center")
    label(c, 1.02, 5.7, "white salts", "muted", "center")
    label(c, 10.3, 5.7, "salts, mostly white", "muted", "center")
    box(c, 2.6, 1.0, 7.4, 5.9, "ink", "#FBF6E9", 1.8, layer=UNDER)
    for k, (s, col) in enumerate(zip(SIGNS, HUES)):
        i, j = divmod(k, 5)
        x, y = 2.78 + 0.9 * j, 4.7 - 1.4 * i
        box(c, x, y - 0.95, x + 0.86, y, "ink", col, 0.8)
        text(c, x + 0.43, y - 0.48, s)
    c.polygon([(7.4, 1.0), (8.0, 0.45), (8.0, 6.2), (7.4, 5.9)], color="ink", fill=tint(BROWN, 0.55), width=1.4)
    dot(c, (7.55, 3.3), "ink", 0.06)
    text(c, 5.0, 5.35, r"\textbf{I2}", MARK)
    label(c, 5.0, 1.5, "groups 3 to 12, in colour", MARK, "center")


@figure("i1-14-summary-critical", size=(FULL, 2.4), kind="drawing",
        alt="Three panels. First, a bath with a tap and a drain: how long does it stay? Second, a pie of shares with one large piece: who digs it? Third, a scale with two pans: what is the other side?")
def summary(c):
    page(c, FULL, 2.4)
    for i, words in enumerate(("How long does it stay?", "Who digs it?", "What is the other side?")):
        x = 0.1 + 4.5 * i
        card(c, x, 0.15, x + 4.3, 5.95, "muted", "white", width=0.8)
        text(c, x + 2.15, 5.4, rf"\strut {words}")
    box(c, 1.05, 1.9, 3.45, 3.3, None, "#BBD9F0", 0)
    c.path([(1.05, 4.0), (1.05, 1.9), (3.45, 1.9), (3.45, 4.0)], color="ink", width=1.8)
    c.path([(0.75, 4.55), (1.6, 4.55), (1.6, 4.3)], color="ink", width=2.4)
    c.segment((1.6, 4.25), (1.6, 3.3), color=BLUE, width=2.2)
    c.arrow((2.25, 1.95), (2.25, 1.25), color=BLUE, width=2.2)
    label(c, 2.25, 0.65, r"store over flow, $\tau = M/F$", MARK, "center")
    ox, oy, r = 6.75, 2.95, 1.45
    a0 = 90
    for share, col in ((0.98, RED), (0.02, GREY)):
        t = np.radians(np.linspace(a0, a0 - 360 * share, 90))
        c.path([(ox, oy)] + [(ox + r * math.cos(u), oy + r * math.sin(u)) for u in t], closed=True, color="ink", fill=tint(col, 0.55), width=0.9)
        a0 -= 360 * share
    text(c, ox, oy - 0.2, "98\\,\\%", RED)
    label(c, 6.75, 0.65, r"gallium: $H = 0.97$", MARK, "center")
    c.segment((11.25, 1.35), (11.25, 4.4), color="ink", width=2.0)
    c.segment((10.6, 1.35), (11.9, 1.35), color="ink", width=2.4)
    c.segment((9.85, 4.3), (12.65, 4.3), color="ink", width=2.0)
    for x, name, col in ((9.95, "gains", GREEN), (12.55, "pays", WRONG)):
        for d in (-0.5, 0.5):
            c.segment((x, 4.3), (x + d, 2.9), color="ink", width=0.7)
        c.path([(x + 0.6 * math.cos(u), 2.9 + 0.35 * math.sin(u)) for u in np.linspace(math.pi, 2 * math.pi, 30)], closed=True, color="ink", fill=tint(col, 0.6), width=1.0)
        label(c, x, 2.2, name, col, "center")
    label(c, 11.25, 0.65, "a sheet with five lines", MARK, "center")
