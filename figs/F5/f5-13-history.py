"""F5, Chapter 13, Section 2: a history that nobody has to remember."""

from _f5_13 import BAD, CHOSEN, FULL, GOOD, LOST, PAPER, RAW, STRUT, arrow, bead, card, code, cross, figure, folder, mid, page, person, say, sheet, tick, tint, tt

STEPS = (("Mon", "35bbe10", "fit the law of the whole run to all 18 runs"), ("", "812765e", "words and units on both axes"), ("", "2132ad6", "larger dots in the plots"),
         ("Tue", "e7702eb", "draw whole runs again, 300 times"), ("", "209d3c9", "the seed stands on the command line"), ("", "375be3d", "the numbers of the paper beside ours"),
         ("Wed", "cc08dc3", "leave out the first reading of each run"), ("", "52144cb", "first page: what each folder holds"), ("Thu", "d247c71", "grey dots in place of red ones"),
         ("", "c2f61fa", "a better word in the first page"))


def halve(n, good):
    """The looks of a search by halving, as (first, last, look, was it good), and the first bad step."""
    first, last, out = 1, n, []
    while first < last:
        look = (first + last) // 2
        out.append((first, last, look, good(look)))
        if good(look):
            first = look + 1
        else:
            last = look
    return out, first


@figure("f5-13-history-as-beads", size=(FULL, 2.85), kind="drawing",
        alt="Ten beads on a vertical string, the oldest at the bottom. Beside each bead stand its number, a short name, and a sentence, from fit the law of the whole run to all 18 runs, on Monday, up to a better word in the first page, on Thursday. The string goes on at the "
            "top as a broken line to the folder as it is now.")
def beads(c):
    page(c, FULL, 2.85)
    x, y0, d = 2.1, 0.45, 0.62
    c.segment((x, y0), (x, y0 + 9 * d), color=CHOSEN, width=2.0)
    c.segment((x, y0 + 9 * d), (x, y0 + 9.9 * d), color=CHOSEN, width=1.4, dash="dashed")
    folder(c, x - 0.4, y0 + 9.95 * d, w=0.8, h=0.52, color=CHOSEN)
    say(c, x + 0.75, y0 + 10.35 * d, "the folder as it is now", color=CHOSEN)
    for k, (day, name, words) in enumerate(STEPS):
        y = y0 + k * d
        bead(c, x, y, r=0.25, words=str(k + 1))
        if day:
            say(c, 0.35, y, day)
        say(c, x + 0.6, y, tt(name), color=RAW)
        say(c, x + 2.25, y, words, 8.8)
    arrow(c, (13.0, 0.5), (13.0, 5.9), color="muted")
    say(c, 12.75, 6.3, "time", color=RAW)


@figure("f5-13-good-sentence-bad-sentence", size=(FULL, 1.95), kind="drawing",
        alt="Three beads, each with two sentences. Instead of changes: words and units on both axes. Instead of fix 2: leave out the first reading of each run. Instead of Wednesday: the seed stands on the command line. The first sentence of each pair has a cross, "
            "the second one a tick.")
def sentence(c):
    page(c, FULL, 1.95)
    say(c, 1.75, 4.5, "helps nobody", color=BAD)
    say(c, 5.75, 4.5, "helps", color=GOOD)
    c.segment((0.6, 0.3), (0.6, 4.1), color=CHOSEN, width=2.0)
    for k, (poor, good) in enumerate((("changes", STEPS[1][2]), ("fix 2", STEPS[6][2]), ("Wednesday", STEPS[4][2]))):
        y = 3.6 - 1.35 * k
        bead(c, 0.6, y)
        card(c, 1.6, y - 0.42, 4.5, y + 0.42, color=BAD)
        say(c, 1.8, y, tt(poor))
        cross(c, 4.15, y, r=0.13)
        card(c, 5.6, y - 0.42, 13.3, y + 0.42, color=GOOD)
        say(c, 5.85, y, good, 6.7)
        tick(c, 12.95, y, r=0.15)


@figure("f5-13-find-the-day", size=(FULL, 2.55), kind="drawing",
        alt="Ten beads in a row, drawn four times below each other. Look 1 is at step 5, it prints 918 and is good, so steps 1 to 5 turn grey. Look 2 is at step 8, it prints 838 and is bad, so steps 9 and 10 turn grey. Look 3 is at step 7, bad. Look 4 is at step 6, "
            "good. Step 7 is left, and it is the one that changed the number.")
def find(c):
    page(c, FULL, 2.55)
    looks, answer = halve(10, lambda step: step < 7)
    assert [x[2] for x in looks] == [5, 8, 7, 6] and answer == 7
    p, x0 = 0.86, 1.85
    for k, (first, last, look, good) in enumerate(looks):
        y = 5.75 - 1.17 * k
        say(c, 0.05, y, f"look {k + 1}", color=RAW)
        c.segment((x0, y), (x0 + 9 * p, y), color="muted", width=1.0)
        for n in range(1, 11):
            asked = first <= n <= last
            bead(c, x0 + (n - 1) * p, y, color=CHOSEN if asked else "muted", k=0.75 if asked else 0.7, words=str(n), dash="solid" if asked else "dashed")
        x = x0 + (look - 1) * p
        c.circle((x, y), 0.38, color=GOOD if good else BAD, width=2.0)
        (tick if good else cross)(c, x, y + 0.6, r=0.14)
        say(c, x0 + 9 * p + 0.6, y, f"step {look}: {918 if good else 838}, {'good' if good else 'bad'}", 3.6, color=GOOD if good else BAD)
    y = 5.75 - 1.17 * 4 - 0.1
    say(c, 0.05, y - 0.12, "left", color=RAW)
    bead(c, x0 + 6 * p, y - 0.1, color=BAD, words="7")
    say(c, x0 + 6 * p + 0.6, y - 0.12, "the number changed here", 6, color=BAD)


@figure("f5-13-what-changed", size=(FULL, 1.5), kind="drawing",
        alt="Four lines of a program. Two are unchanged. Then a line with a minus: times = append(times, t[i]). Then a line with a plus: times = append(times, t[i]-t[1]). Words beside them say: taken out, the clock runs on; and put in, the clock is set back.")
def changed(c):
    page(c, FULL, 1.5)
    texts = [" dye := (end - absorbance) / 0.015", " for i := 1; i < len(t); i++ {", "-times = append(times, t[i])", "+times = append(times, t[i]-t[1])"]
    code(c, 0.1, 3.25, texts, 7.3, step=0.66, marks={(2, 0, 33): BAD, (3, 0, 33): GOOD})
    for k, words, color in ((0, "as before", RAW), (1, "begin with the second reading", RAW), (2, "taken out: the clock runs on", BAD), (3, "put in: the clock is set back", GOOD)):
        y = 3.25 - 0.12 - 0.66 * (k + 0.5)
        c.segment((7.45, y), (7.85, y), color=color, width=1.0)
        say(c, 7.98, y, words, 5.4, color=color)


@figure("f5-13-two-people-one-line", size=(FULL, 2.6), kind="drawing",
        alt="At the top one line of a program, dye := (end - absorbance) / 0.015. Two arrows go down from it. On the left you have added a comment with the unit, per micromole per litre. On the right An has made 0.0159 of the number. Both arrows end at one box "
            "with the word conflict and the sentence: the program stops, and two people talk.")
def two(c):
    page(c, FULL, 2.6)
    base = "dye := (end - absorbance) / 0.015"
    card(c, 3.3, 5.45, 10.16, 6.2, fill=PAPER)
    say(c, 3.55, 5.82, tt(base))
    say(c, 0.4, 5.82, "in the morning", color=RAW)
    arrow(c, (5.4, 5.35), (3.9, 4.75))
    arrow(c, (8.1, 5.35), (9.6, 4.75))
    person(c, 0.75, 3.0, h=1.5, color=CHOSEN)
    person(c, 12.7, 3.0, h=1.5, color=LOST)
    mid(c, 0.75, 2.65, "you", color=CHOSEN)
    mid(c, 12.7, 2.65, "An", color=LOST)
    card(c, 1.75, 3.05, 6.55, 4.65, color=CHOSEN)
    say(c, 1.95, 4.2, tt("... / 0.015"))
    say(c, 1.95, 3.5, tt("// per") + " µmol/L", color=CHOSEN)
    card(c, 6.95, 3.05, 11.75, 4.65, color=LOST)
    say(c, 7.15, 4.2, tt("... / 0.0159"), color=LOST)
    say(c, 7.15, 3.5, "from another book", 4.4, color=RAW)
    arrow(c, (3.9, 2.95), (5.2, 1.75))
    arrow(c, (9.6, 2.95), (8.3, 1.75))
    card(c, 3.0, 0.2, 10.46, 1.65, color=BAD, fill=tint(BAD, 0.93), width=1.4)
    mid(c, 6.73, 1.22, "conflict", color=BAD)
    mid(c, 6.73, 0.65, "The program stops. Two people talk.", 7.2)


@figure("f5-13-never-in-the-history", size=(FULL, 2.35), kind="drawing",
        alt="Three things on the left, each with a crossed arrow to a string of beads in the middle, and with an arrow to its right place. A password goes outside of the folder, and a new one is made if it slipped in. Names of people go into a locked place. A file "
            "of 136 megabytes goes into an archive, and only its address and checksum go into the history.")
def never(c):
    page(c, FULL, 2.35)
    c.segment((6.9, 0.2), (6.9, 5.75), color=CHOSEN, width=2.0)
    for k in range(6):
        bead(c, 6.9, 0.45 + 1.0 * k, r=0.24)
    rows = ((4.75, "a password", "outside of the folder", "slipped in? Make a new one"), (2.85, "names of people", "a locked place", "with its own rules"),
            (0.95, "136 megabytes", "an archive", "address and checksum go in"))
    for y, what, where, more in rows:
        card(c, 0.05, y - 0.7, 4.6, y + 0.7, fill="#FBFCFD")
        say(c, 1.75, y, what, 2.75)
        arrow(c, (4.7, y), (6.45, y), color=BAD)
        cross(c, 5.5, y, r=0.24)
        card(c, 7.85, y - 0.7, 13.4, y + 0.7, color=GOOD, fill=tint(GOOD, 0.94))
        say(c, 8.05, y + 0.27, where, 5.2, color=GOOD)
        say(c, 8.05, y - 0.27, more, 5.25)
    # a key, a card with a face, and a pile of sheets
    c.circle((0.55, 4.75), 0.24, color="ink", width=1.6)
    c.path([(0.79, 4.75), (1.45, 4.75), (1.45, 4.5)], color="ink", width=1.8)
    c.segment((1.2, 4.75), (1.2, 4.55), color="ink", width=1.8)
    person(c, 0.85, 2.4, h=0.95, color=RAW)
    for k in range(4):
        sheet(c, 0.4 + 0.14 * k, 0.45 + 0.09 * k, w=0.55, h=0.72, kind="raw", rows=0 if k < 3 else 3)


@figure("f5-13-check-history", size=(FULL, 1.75), kind="drawing",
        alt="Twelve beads on a string, numbered from 1 to 12. Four of them have a ring, because somebody has looked at them: steps 1 and 6 are good, with a tick, and steps 9 and 12 are bad, with a cross.")
def check(c):
    page(c, FULL, 1.75)
    p, x0, y = 1.12, 0.57, 2.2
    c.segment((x0, y), (x0 + 11 * p, y), color=CHOSEN, width=2.0)
    for n in range(1, 13):
        x = x0 + (n - 1) * p
        bead(c, x, y, r=0.31, words=str(n))
        if n in (1, 6, 9, 12):
            good = n in (1, 6)
            c.circle((x, y), 0.45, color=GOOD if good else BAD, width=2.0)
            (tick if good else cross)(c, x, y + 0.85, r=0.18)
            mid(c, x, y - 0.95, "good" if good else "bad", color=GOOD if good else BAD)
    mid(c, x0, 3.95, "Monday", color=RAW)
    mid(c, x0 + 11 * p - 0.1, 3.95, "Friday", color=RAW)
    arrow(c, (x0 + 0.9, 3.95), (x0 + 11 * p - 0.95, 3.95), color="muted")
    c.text((6.73, 0.4), STRUT + "The melting point from the fit: which step changed it?", color=RAW)
