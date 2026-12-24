"""F5, Chapter 12: the parts of an address, a question and its answer, three digits, a record in drawers, and the practice server."""

from _f5_12 import BAD, CHOSEN, FINE, GOOD, LOST, PAPER, PITCH, RAW, STRUT, box, card, computer, cross, page, row, tick, tint, tt

from chb.figlib import BACK, FULL, figure


@figure("f5-12-address-in-parts", size=(FULL, 1.75), kind="drawing",
        alt="The address http://127.0.0.1:8012/record/water in large type, with a bracket under each part. http is the language, 127.0.0.1 is the computer, here your own, 8012 is the door, and /record/water is the path.")
def address(c):
    page(c, FULL, 1.75)
    words, p, x = "http://127.0.0.1:8012/record/water", 0.36, 0.6
    parts = ((0, 3, "the language", CHOSEN, 0), (7, 15, "the computer (this one)", "ink", 1), (17, 20, "the door", LOST, 0), (21, 33, "the path", GOOD, 1))
    marks = {k: colour for a, b, _, colour, _ in parts for k in range(a, b + 1)}
    box(c, 0.2, 2.75, 13.26, 3.85, color="muted", fill=PAPER, width=0.8)
    row(c, x, 3.3, words, size="Large", pitch=p, marks={k: marks.get(k, RAW) for k in range(len(words))})
    for a, b, name, colour, low in parts:
        x0, x1, y = x + a * p + 0.04, x + (b + 1) * p - 0.04, 2.4
        c.path([(x0, y + 0.15), (x0, y), (x1, y), (x1, y + 0.15)], color=colour, width=1.4)
        yy = 0.75 if low else 1.55
        c.segment(((x0 + x1) / 2, y), ((x0 + x1) / 2, yy + 0.3), color=colour, width=1.0)
        c.text(((x0 + x1) / 2, yy), STRUT + name, color=colour)


@figure("f5-12-question-and-answer", size=(FULL, 2.9), kind="drawing",
        alt="Two programs on one computer, your program at the left and the server at the right. The question goes to the right: GET /record/water, and the name of the program. The answer comes back to the left in three parts: 200 OK, the kind application/json, and the "
            "text of the record.")
def question(c):
    page(c, FULL, 2.9)
    for x, name in ((1.35, "your program"), (12.1, "the server")):
        computer(c, x, 3.0, w=2.3, h=1.7)
        c.text((x, 2.6), STRUT + name, size=FINE)
    c.rounded_rect(3.05, 4.95, 9.9, 6.95, 0.15, color=CHOSEN, width=1.2, fill="white")
    c.text((3.35, 6.55), STRUT + "the question", pos="right", gap=0, color=CHOSEN)
    row(c, 3.35, 5.95, "GET /record/water")
    row(c, 3.35, 5.4, "User-Agent: Go-http-client/1.1")
    c.arrow((9.95, 5.9), (10.95, 5.1), color=CHOSEN, width=1.8)
    c.segment((2.05, 5.2), (3.0, 5.9), color=CHOSEN, width=1.8)
    c.rounded_rect(3.05, 0.2, 10.75, 4.35, 0.15, color=GOOD, width=1.2, fill="white")
    c.text((3.35, 3.95), STRUT + "the answer", pos="right", gap=0, color=GOOD)
    for y, words, what in ((3.35, "200 OK", "three digits"), (2.75, "Content-Type: application/json", "")):
        row(c, 3.35, y, words)
        if what:
            c.text((7.0, y), STRUT + what, pos="right", gap=0, color=RAW)
    c.text((9.2, 2.75), STRUT + "the kind", pos="right", gap=0, size=FINE, color=RAW)
    c.path([(3.35, 2.35), (10.45, 2.35)], color="muted", width=0.8, dash="dashed")
    for k, words in enumerate(('{"number": "7732-18-5",', ' "name": "water",', ' "mass": 18.015, ... }')):
        row(c, 3.35, 1.9 - 0.55 * k, words)
    c.text((8.6, 1.9), STRUT + "the text", pos="right", gap=0, color=RAW)
    c.segment((11.3, 2.3), (10.8, 1.7), color=GOOD, width=1.8)
    c.arrow((3.0, 1.7), (2.1, 2.3), color=GOOD, width=1.8)


@figure("f5-12-status-three-digits", size=(FULL, 2.7), kind="drawing",
        alt="Five rows. 200, here you are: read the text and check it. 301, it moved: correct the address in your list. 404, not here: write it down and go on. 429, too fast: wait, and then longer. 500, broken inside: stop, and come back another day.")
def status(c):
    page(c, FULL, 2.7)
    rows = (("200", "here you are", "read the text, and check it", GOOD), ("301", "it moved", "correct the address in your list", CHOSEN),
            ("404", "we do not have it", "write it down, and go on", RAW), ("429", "too fast", "wait, and wait longer next time", LOST),
            ("500", "something broke in here", "stop, and come back another day", BAD))
    for k, (digits, says, does, colour) in enumerate(rows):
        y = 5.55 - 1.23 * k
        c.rounded_rect(0.1, y - 0.45, 2.1, y + 0.45, 0.15, color=colour, width=1.6, fill=tint(colour, 0.86))
        row(c, 0.55, y, digits, size="Large", pitch=0.37, color=colour)
        c.text((2.5, y), STRUT + says, pos="right", gap=0)
        c.arrow((6.75, y), (7.45, y), color="muted", width=1.5)
        c.text((7.75, y), STRUT + does, pos="right", gap=0, color=colour)
    c.text((2.5, 6.4), STRUT + "what the server says", pos="right", gap=0, size=FINE, color=RAW)
    c.text((7.75, 6.4), STRUT + "what your program does", pos="right", gap=0, size=FINE, color=RAW)


@figure("f5-12-check-status", size=(FULL, 2.55), kind="drawing",
        alt="Check question. Four answers. A: 200, the kind is text/html, and the text begins with doctype html. B: 301, with the new address /record/salt. C: 429, with the text too fast. D: 404, with the text no such record.")
def check(c):
    page(c, FULL, 2.55)
    cards = (("A", "200", ["Content-Type: text/html", "<!doctype html>"]), ("B", "301", ["Location: /record/salt", ""]),
             ("C", "429", ["Content-Type: text/plain", "too fast"]), ("D", "404", ["Content-Type: text/plain", "no such record"]))
    for k, (letter, digits, words) in enumerate(cards):
        x0, y0 = 0.05 + 6.78 * (k % 2), 3.35 - 3.25 * (k // 2)
        card(c, x0, y0, x0 + 6.58, y0 + 3.05, fill="#FBFCFD")
        c.text((x0 + 0.35, y0 + 2.45), STRUT + r"\textbf{" + letter + "}", pos="right", gap=0, color=CHOSEN)
        row(c, x0 + 1.0, y0 + 2.45, digits, size="Large", pitch=0.37)
        for i, w in enumerate(words):
            row(c, x0 + 1.0, y0 + 1.45 - 0.65 * i, w, color=RAW)


@figure("f5-12-answer-as-text", size=(FULL, 2.4), kind="drawing",
        alt="At the left the text of a record in JSON with five lines: number, name, formula, mass, unit. At the right a box with five drawers in another order: Name, Formula, Mass, Unit, Number. An arrow goes from each line to the drawer with the same name.")
def answer(c):
    page(c, FULL, 2.4)
    text = ('{"number": "7732-18-5",', ' "name": "water",', ' "formula": "H2O",', ' "mass": 18.015,', ' "unit": "g/mol" }')
    drawers = (("Name", "water", 1), ("Formula", "H2O", 2), ("Mass", "18.015", 3), ("Unit", "g/mol", 4), ("Number", "7732-18-5", 0))
    c.text((0.1, 5.75), STRUT + "the text that came", pos="right", gap=0, color=RAW)
    c.text((8.0, 5.75), STRUT + "the box in the program", pos="right", gap=0, color=RAW)
    box(c, 0.1, 0.35, 5.4, 5.35, color="muted", fill=PAPER, width=0.8)
    ys = [4.8 - 0.98 * k for k in range(5)]
    for y, words in zip(ys, text, strict=True):
        row(c, 0.35, y, words, pitch=0.2)
    for y, (name, value, k) in zip(ys, drawers, strict=True):
        box(c, 8.0, y - 0.4, 13.3, y + 0.4, fill=tint(CHOSEN, 0.9), width=1.0)
        c.path([(10.1, y - 0.4), (10.1, y + 0.4)], color="muted", width=0.7)
        row(c, 8.2, y, name, color=CHOSEN)
        row(c, 10.3, y, value)
        x = 0.35 + 0.2 * len(text[k]) + 0.1
        c.arrow((max(x, 4.4) + 0.1 if x < 5.3 else 5.45, ys[k]), (7.92, y), color=LOST if k == 0 else "muted", width=1.4)


@figure("f5-12-small-server", size=(FULL, 3.0), kind="drawing",
        alt="The paths of the practice server and what comes back. water and salt: 200 and the record. table-salt: 301, go to salt. caffeine: three seconds, then 200. sugar: 429, 429, and then 200. ice: always 429. aspirin: 200 with a page. quartz: 500. every other path: 404.")
def server(c):
    page(c, FULL, 3.0)
    rows = (("water", [("200", GOOD)], "the record, at once"), ("salt", [("200", GOOD)], "the record, at once"),
            ("table-salt", [("301", CHOSEN)], "it moved to salt"), ("caffeine", [("200", GOOD)], "the record, after 3 seconds"),
            ("sugar", [("429", LOST), ("429", LOST), ("200", GOOD)], "the third question works"), ("ice", [("429", LOST)] * 3, "too fast, every time"),
            ("aspirin", [("200", BAD)], "a page, and no record"), ("quartz", [("500", BAD)], "broken in here"), ("(others)", [("404", RAW)], "no such record"))
    c.rounded_rect(3.55, 0.12, 8.0, 7.5, 0.2, color="ink", width=1.4, fill="#F8FAFC")
    c.text((1.7, 7.15), STRUT + r"/record/ and ...", size=FINE, color=RAW)
    c.text((5.78, 7.15), STRUT + "the server", size=FINE, color=RAW)
    c.text((8.6, 7.15), STRUT + "what comes back", pos="right", gap=0, size=FINE, color=RAW)
    for k, (name, digits, what) in enumerate(rows):
        y = 6.45 - 0.735 * k
        row(c, 0.2, y, name)
        c.arrow((2.6, y), (3.45, y), color="muted", width=1.2)
        for i, (d, colour) in enumerate(digits):
            x = 3.85 + 1.35 * i
            c.rounded_rect(x, y - 0.28, x + 1.05, y + 0.28, 0.1, color=colour, width=1.2, fill=tint(colour, 0.86))
            c.text((x + 0.52, y), tt(d), color=colour)
        c.arrow((8.05, y), (8.5, y), color="muted", width=1.2)
        c.text((8.65, y), STRUT + what, pos="right", gap=0, color=digits[-1][1])


@figure("f5-12-answer-that-is-a-page", size=(FULL, 2.5), kind="drawing",
        alt="Two answers side by side. Both begin with 200 OK. The left one has the kind application/json and the text of a record, with a tick. The right one has the kind text/html and a page that says: Sorry, our records are asleep, please come back on Monday, with a cross.")
def sorry(c):
    page(c, FULL, 2.5)
    for k, (kind, good, words) in enumerate((("application/json", True, ['{"number": "7647-14-5",', ' "name": "salt",', ' "mass": 58.44, ... }']),
                                             ("text/html", False, ["<!doctype html>", "<title>Sorry</title>", "<p>Our records are asleep."]))):
        x0, colour = 0.05 + 6.78 * k, GOOD if good else BAD
        card(c, x0, 0.1, x0 + 6.58, 6.2, color=colour, width=1.4)
        row(c, x0 + 0.4, 5.55, "200 OK", size="large", pitch=0.25)
        c.text((x0 + 6.2, 5.55), STRUT + "the same", pos="left", gap=0, color=RAW)
        c.segment((x0 + 0.4, 5.0), (x0 + 6.2, 5.0), color="light", width=1.0, layer=BACK)
        row(c, x0 + 0.4, 4.45, kind, color=colour)
        (tick if good else cross)(c, x0 + 5.9, 4.45)
        box(c, x0 + 0.3, 1.45, x0 + 6.28, 3.85, color="muted", fill=PAPER, width=0.7)
        for i, w in enumerate(words):
            row(c, x0 + 0.5, 3.3 - 0.65 * i, w)
        c.text((x0 + 3.29, 0.75), STRUT + ("a record for the program" if good else "a page for people"), color=colour)
    assert 26 * PITCH + 0.5 < 6.28
