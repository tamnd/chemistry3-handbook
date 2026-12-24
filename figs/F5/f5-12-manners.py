"""F5, Chapter 12: questions in an hour, the queue at the door, the page of rules, the store, the name, and the waits."""

import math

from _f5_12 import BAD, CHOSEN, FINE, GOOD, LOST, PAPER, RAW, STRUT, Frame, box, card, cross, dot, page, row, tick, tint, tt

from chb.figlib import BACK, FULL, figure

HOUR = 3600
PROGRAMS, SERVED = 10, 2                                   # programs at the door, and answers in a second


def queue(every, seconds):
    """How many questions wait after so many seconds, when each program asks once in `every` seconds."""
    return max(0.0, (PROGRAMS / every - SERVED) * seconds)


@figure("f5-12-ask-in-a-loop", size=(FULL, 2.3), kind="graph",
        alt="Four bars on a scale that goes up by ten at each mark, from 1 to 100,000. With no pause: 36,000 questions in an hour. With a pause of one second: 3273. With a store on the first day: 50. With a store on the second day: 0, no bar.")
def loop(c):
    page(c, FULL, 2.3)
    bars = (("no pause", HOUR * 10, BAD), ("a pause of 1 s", int(HOUR / 1.1 + 0.5), LOST), ("a store, first day", 50, GOOD), ("a store, second day", 0, GOOD))
    assert [n for _, n, _ in bars] == [36000, 3273, 50, 0]
    x0, w, y0 = 4.0, 8.6, 1.35
    for k in range(6):
        x = x0 + w * k / 5
        c.segment((x, y0), (x, 5.55), color="light", width=0.8, layer=BACK)
        c.text((x, 1.0), STRUT + ("1", "10", "100", "1000", "10,000", "100,000")[k], size=FINE)
    for k, (name, n, colour) in enumerate(bars):
        y = 5.0 - 1.0 * k
        c.text((3.75, y), STRUT + name, pos="left", gap=0)
        if n:
            x1 = x0 + w * math.log10(n) / 5
            c.polygon([(x0, y - 0.32), (x1, y - 0.32), (x1, y + 0.32), (x0, y + 0.32)], fill=tint(colour, 0.55), color=colour, width=1.0)
            inside = k == 0
            c.text((x1 - 0.15 if inside else x1 + 0.15, y), STRUT + (f"{n:,}" if n > 9999 else str(n)), pos="left" if inside else "right", gap=0)
        else:
            c.text((x0 + 0.15, y), STRUT + "0", pos="right", gap=0)
    c.segment((x0, y0), (x0, 5.55), color="ink", width=1.1)
    c.text((x0 + w / 2, 0.4), STRUT + "questions in an hour", color=RAW)


@figure("f5-12-queue-at-the-door", size=(FULL, 2.9), kind="graph",
        alt="The number of questions in the queue in one minute, for ten programs and a service that gives two answers in a second. If each program asks once in 5 seconds, no queue. Once in 4 seconds: 30 after a minute. Once in 2 seconds: 180 after a minute. At the right "
            "the queue of 180 stands at a door, as 18 dots of ten questions each.")
def door(c):
    page(c, FULL, 2.9)
    f = Frame(c, 1.2, 1.3, 6.3, 5.0, (0, 60), (0, 200))
    f.bottom((0, 20, 40, 60), name="seconds")
    f.left((0, 50, 100, 150, 200), name="questions that wait")
    for every, colour, width, dash in ((5, GOOD, 2.2, "solid"), (4, LOST, 1.8, "dashed"), (2, CHOSEN, 2.6, "solid")):
        c.path([f.at(0, queue(every, 0)), f.at(60, queue(every, 60))], color=colour, width=width, dash=dash)
        px, py = f.at(60, queue(every, 60))
        c.text((px + 0.15, py + (0.12 if every == 5 else 0.0)), STRUT + f"every {every} s", pos="right", gap=0, color=colour)
    assert (queue(5, 60), queue(4, 60), queue(2, 60)) == (0, 30, 180)
    c.polygon([(12.15, 3.4), (13.3, 3.4), (13.3, 5.9), (12.15, 5.9)], fill="#E9DFC8", color="ink", width=1.4)
    dot(c, (12.4, 4.6), 0.07)
    c.text((12.72, 6.25), STRUT + "2 in a second", size=FINE, color=RAW)
    for k in range(18):
        dot(c, (11.8 - 0.36 * (k % 6), 3.65 + 0.42 * (k // 6)), 0.13, color=CHOSEN)
    c.text((11.4, 2.95), STRUT + "180 after a minute", size=FINE, color=CHOSEN)
    c.text((11.4, 2.5), STRUT + "(a dot is ten)", size=FINE, color=RAW)


@figure("f5-12-page-of-rules", size=(FULL, 2.4), kind="drawing",
        alt="A page of rules with two groups. The first group is for every program, with a star: a pause of 1 second, the folder drafts is closed, the folder drafts/old is open again. The second group is for the program picture-collector, and the whole place is closed for it.")
def rules(c):
    page(c, FULL, 2.4)
    box(c, 0.1, 0.15, 6.4, 5.95, color="muted", fill=PAPER, width=0.8)
    text = (("User-agent: *", "for every program", CHOSEN), ("Crawl-delay: 1", "wait 1 s between two questions", "ink"), ("Disallow: /drafts/", "closed", BAD),
            ("Allow: /drafts/old/", "open again: the longer line counts", GOOD), None, ("User-agent: picture-collector", "only for the program of this name", CHOSEN),
            ("Disallow: /", "closed, the whole place", BAD))
    for k, line in enumerate(text):
        if line is None:
            continue
        y = 5.45 - 0.8 * k
        words, what, colour = line
        row(c, 0.35, y, words, pitch=0.2, color=colour if words.startswith("User") else "ink")
        c.path([(0.35 + 0.2 * len(words) + 0.12, y), (6.85, y)], color="muted", width=0.8, dash="dotted")
        c.text((7.0, y), STRUT + what, pos="right", gap=0, color=colour)


@figure("f5-12-store-of-answers", size=(FULL, 3.1), kind="drawing",
        alt="A way with three doors. First door: is the answer in the store? Yes: take it, and no question goes out. No: second door, do the rules allow it? No: stop. Yes: ask once. Third door: is it a good answer? No: stop, and nothing is kept. Yes: put it in the store and take it.")
def store(c):
    page(c, FULL, 3.1)
    doors = ((1.75, "In the store?"), (6.73, "Do the rules allow it?"), (11.5, "A good answer?"))
    for x, words in doors:
        w = 1.68 if x < 11 else 1.5
        c.polygon([(x - w, 5.3), (x + w, 5.3), (x + w, 6.5), (x - w, 6.5)], fill=tint(CHOSEN, 0.88), color=CHOSEN, width=1.4)
        c.text((x, 5.9), STRUT + words)
    c.text((1.75, 7.35), STRUT + "an address")
    c.arrow((1.75, 7.05), (1.75, 6.55), color="ink", width=1.6)
    for a, b, words in ((3.48, 5.0, "no"), (8.46, 9.95, "yes: ask")):
        c.arrow((a, 5.9), (b, 5.9), color="ink", width=1.6)
        c.text(((a + b) / 2, 6.25), STRUT + words, size=FINE)
    for x, good, word, words in ((1.75, True, "yes", ("Take it.", "No question goes out.")), (6.73, False, "no", ("Stop.", "Do not look for", "a way round.")),
                                 (11.5, False, "no", ("Stop, and say so.", "A refusal is", "never kept."))):
        colour = GOOD if good else BAD
        c.arrow((x, 5.25), (x, 4.35), color=colour, width=1.6)
        c.text((x + 0.2, 4.8), STRUT + word, pos="right", gap=0, size=FINE, color=colour)
        w = 1.7 if x < 11 else 1.5
        card(c, x - w, 2.35, x + w, 4.3, color=colour, width=1.2)
        for i, w in enumerate(words):
            c.text((x, 3.95 - 0.58 * i), STRUT + w, color=colour if i == 0 else "ink")
    c.path([(13.0, 5.9), (13.35, 5.9), (13.35, 1.2)], color=GOOD, width=1.6)
    c.arrow((13.35, 1.2), (9.0, 1.2), color=GOOD, width=1.6)
    c.text((11.3, 1.55), STRUT + "yes: keep it", size=FINE, color=GOOD)
    c.rounded_rect(4.4, 0.45, 8.95, 1.95, 0.15, color=GOOD, width=1.6, fill="#DBEAFE")
    c.text((6.67, 1.5), STRUT + "the store")
    c.text((6.67, 0.92), STRUT + "one file for each answer", size=FINE, color=RAW)
    c.arrow((4.35, 1.2), (1.75, 2.28), color=GOOD, width=1.6)


@figure("f5-12-what-you-tell-them", size=(FULL, 2.7), kind="drawing",
        alt="Two questions for the record of water. The upper one has the path /record/water and the name ask-lab/1.0, with a tick. The lower one has a longer address with a name, a street and a reason in it, all marked, and it says that it is a browser, with a cross. The person and "
            "the place are invented.")
def tell(c):
    page(c, FULL, 2.7)
    c.text((6.0, 6.35), STRUT + "what the other side reads in its log", color=RAW)
    for y0, h, good, words in ((3.95, 1.9, True, ("GET /record/water", "User-Agent: ask-lab/1.0")),
                               (0.15, 3.5, False, ("GET /record/water?name=Kim+Lee", "   &street=Mill+Road+4", "   &why=my+homework+is+late", "User-Agent: Mozilla/5.0"))):
        colour = GOOD if good else BAD
        card(c, 0.1, y0, 13.36, y0 + h, color=colour, width=1.4)
        (tick if good else cross)(c, 0.6, y0 + h - 0.6)
        for i, w in enumerate(words):
            y = y0 + h - 0.6 - 0.75 * i
            row(c, 1.2, y, w)
            if good or i == 3:
                note = ("the thing you want", "which program asks")[i] if good else "it says that it is a browser"
            else:
                note = ("who you are", "where you live", "why you ask")[i]
                a = w.index("=") + 1
                box(c, 1.2 + 0.19 * a, y - 0.27, 1.2 + 0.19 * len(w) + 0.04, y + 0.27, color=LOST, fill=tint(LOST, 0.8), width=0.7)
            c.text((8.2, y), STRUT + note, pos="right", gap=0, color=RAW if good else LOST)
    c.text((13.1, 0.5), STRUT + "invented", pos="left", gap=0, size=FINE, color=RAW)


@figure("f5-12-wait-twice-as-long", size=(FULL, 1.85), kind="drawing",
        alt="A line of time from 0 to 15 seconds. Questions go out at 0, 1, 3, 7 and 15 seconds, and each gets 429. The pauses between them are 1, 2, 4 and 8 seconds. After the fifth question the program stops.")
def wait(c):
    page(c, FULL, 1.85)
    s = 11.6 / 15
    at, times = 0, [0]
    for pause in (1, 2, 4, 8):
        a, b = 0.6 + s * at, 0.6 + s * (at + pause)
        c.polygon([(a, 1.75), (b, 1.75), (b, 2.5), (a, 2.5)], fill=tint(CHOSEN, 0.88 if pause in (1, 4) else 0.75), color=CHOSEN, width=0.9)
        c.text(((a + b) / 2, 2.12), STRUT + (f"{pause} s" if pause > 1 else "1"), color=CHOSEN)
        at += pause
        times.append(at)
    assert times == [0, 1, 3, 7, 15]
    c.arrow((0.4, 1.3), (13.2, 1.3), color="ink", width=1.2)
    for t in times:
        x = 0.6 + s * t
        c.segment((x, 1.2), (x, 1.4), color="ink", width=1.0)
        c.text((x, 0.9), STRUT + str(t), size=FINE)
        c.segment((x, 2.55), (x, 3.05), color=LOST, width=1.4)
        c.text((x, 3.4), tt("429"), color=LOST)
    cross(c, 0.6 + s * 15 + 0.75, 3.4)
    c.text((11.9, 4.05), STRUT + "stop after the fifth", color=BAD)
    c.text((6.4, 0.4), STRUT + "seconds since the first question", color=RAW)


@figure("f5-12-check-manners", size=(FULL, 2.75), kind="drawing",
        alt="Check question. Four cards of programs. A: no name, ten questions in a second, keeps nothing. B: ask-lab/1.0, waits one second, keeps the answers. C: it says that it is a browser, waits five seconds. D: ask-more/2.1, waits one second, and after a no it comes back from another "
            "address.")
def check(c):
    page(c, FULL, 2.75)
    cards = (("A", "(no name)", ["10 questions in a second", "keeps nothing"]), ("B", "ask-lab/1.0", ["waits 1 s after each answer", "keeps the answers"]),
             ("C", "Mozilla/5.0", ["waits 5 s after each answer", "is no browser at all"]), ("D", "ask-more/2.1", ["waits 1 s after each answer", "after a no, it comes back", "from another address"]))
    for k, (letter, name, words) in enumerate(cards):
        x0, y0 = 0.05 + 6.78 * (k % 2), 3.6 - 3.5 * (k // 2)
        card(c, x0, y0, x0 + 6.58, y0 + 3.3, fill="#FBFCFD")
        c.text((x0 + 0.35, y0 + 2.75), STRUT + r"\textbf{" + letter + "}", pos="right", gap=0, color=CHOSEN)
        row(c, x0 + 1.0, y0 + 2.75, name, pitch=0.2)
        c.segment((x0 + 0.35, y0 + 2.35), (x0 + 6.2, y0 + 2.35), color="light", width=0.9)
        for i, w in enumerate(words):
            c.text((x0 + 1.0, y0 + 1.85 - 0.6 * i), STRUT + w, pos="right", gap=0, color=RAW)
