"""Shared by the figures of F2, Chapter 12: a page of a notebook, the hour that two pages tell, and the stranger with the questions.

A drawing is in centimetres. The hand of the writer is italic and blue, print is black. The hour is an example that this book made up:
20.0 g of sand, 10.0 g of salt and 2.0 g of steel clips, and what came back.
"""

import math

from chb.figlib import tint

INK = "#1F3F77"          # the hand of the writer
ASK = "#B3471B"          # a question of the stranger, a gap
OK = "#0F6868"           # what answers it
PAPER = "#FBF6E6"
RULE = "#C9D6DF"
WOOD = "#8A6A2F"
WATER = "#3B78A8"
STEEL = "#5F6B78"
STEP = 0.42

START = {"sand": 20.0, "salt": 10.0, "clips": 2.0}
SAND, SALT, CLIPS = (21.0, 1.2), (12.6, 3.0), 2.0      # display and empty vessel, in g
BACK = {"sand": round(SAND[0] - SAND[1], 1), "salt": round(SALT[0] - SALT[1], 1), "clips": CLIPS}
assert BACK == {"sand": 19.8, "salt": 9.6, "clips": 2.0}
TOTAL, FOUND = round(sum(START.values()), 1), round(sum(BACK.values()), 1)
assert (TOTAL, FOUND, round(TOTAL - FOUND, 1), round(100 * FOUND / TOTAL, 1)) == (32.0, 31.4, 0.6, 98.1)

POOR = ["Tuesday", "Separated the mixture.", "Got the clips out.", "Added water, filtered it.", "Added the rest, warmed,", "worked well.", "Salt: 12.6"]
GOOD = [("date", "Tue 14 April 2026"), ("aim", "Aim: part sand, salt, clips; get all back"), ("plan", "Plan: magnet, water, filter, then dry"),
        ("risk", "Risk: magnet, clips and button battery"), ("numbers", "In: sand 20.0, salt 10.0, clips 2.0 g"),
        ("did", "16:18  clips out, dry, with a magnet"), ("did", "16:25  50 mL tap water, 40 °C, stirred"), ("saw", "16:31  cloudy, sand below, no salt seen"),
        ("did", "16:34  coffee filter leaks; new one, 16:38"), ("did", "16:44  into a dish; two rinses, 15 mL each"), ("did", "16:52  dish and filter stand to dry"),
        ("saw", "Fri 17: dry, same numbers as Thu 16"), ("numbers", "sand  21.0 - 1.2 (filter) = 19.8 g"), ("numbers", "salt  12.6 - 3.0 (dish) = 9.6 g"),
        ("numbers", "clips 2.0 g.  All: 31.4 of 32.0 g"), ("think", "0.6 g gone. In the first filter?"), ("think", "Next time weigh that too.")]
# line of the poor page (from 0), the question, the field of the good page that answers it
QUESTIONS = [(0, "Which Tuesday?", "date"), (1, "How much of each was in it?", "numbers"), (2, "Out with what?", "did"), (3, "How much water?", "did"),
             (3, "Filtered through what?", "did"), (4, "The rest of what?", "did"), (4, "Warmed to what?", "did"), (5, "What does “well” look like?", "saw"),
             (6, "Grams? With the dish?", "numbers")]
NEW = ("How long did you stir?", "did")
FIELDS = [("date", "Date", "When was it?"), ("aim", "Aim", "What do I want to know?"), ("plan", "Plan", "What do I mean to do?"), ("risk", "Risk", "What can hurt, and whom?"),
          ("did", "What I did", "Which step, how much, at what time?"), ("saw", "What I saw", "What would a camera have caught?"),
          ("numbers", "Numbers", "What did the display say, and with which vessel?"), ("think", "What I think", "What does it mean, and what next?")]
assert len(QUESTIONS) == 9


def open_questions(done):
    """The questions that are still open when the fields in `done` are filled in."""
    left = [q for _, q, f in QUESTIONS if f not in done]
    return left + ([NEW[0]] if NEW[1] in done else [])


assert len(open_questions([])) == 9 and open_questions([k for k, _, _ in FIELDS]) == [NEW[0]]


def tex(s):
    """A hyphen between spaces is the sign of a difference."""
    return s.replace(" - ", r" $-$ ").replace("%", r"\%")


def hand(c, x, y, s, color=INK, size="footnotesize", pos="right"):
    c.text((x, y), r"\strut\textit{" + tex(s) + "}", pos=pos, gap=0, size=size, color=color)


def said(c, x, y, s, color="ink", size="footnotesize", pos="right"):
    c.text((x, y), r"\strut " + tex(s), pos=pos, gap=0, size=size, color=color)


def page(c, x0, y0, x1, y1, step=STEP, first=0.5, margin=0.0, holes=True):
    """An empty page with lines. Gives the function from the number of a line to its y. margin draws a line for the margin."""
    c.polygon([(x0 + 0.07, y0 - 0.07), (x1 + 0.07, y0 - 0.07), (x1 + 0.07, y1 - 0.07), (x0 + 0.07, y1 - 0.07)], fill=tint(STEEL, 0.6), color=None)
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=PAPER, width=0.8)
    y = y1 - first - step / 2
    while y > y0 + 0.08:
        c.segment((x0 + 0.05, y), (x1 - 0.05, y), color=RULE, width=0.5)
        y -= step
    if margin:
        c.segment((x0 + margin, y0), (x0 + margin, y1), color="#D9A79A", width=0.6)
    return lambda i: y1 - first - i * step + 0.02


def number(c, p, n, colour=ASK, r=0.19):
    c.circle(p, r, fill=colour, color="white", width=0.7)
    c.text(p, str(n), color="white", gap=0, size="footnotesize")


def strike(c, x0, x1, y, colour=INK, width=0.9):
    c.segment((x0, y + 0.01), (x1, y + 0.03), color=colour, width=width)


def head(c, x, y, r=0.34, hair="#3D2B1F", skin="#C98F62", cloth="#4C7391"):
    """The stranger: a head with shoulders, the chin at y."""
    c.path([(x - 1.5 * r, y - 1.35 * r), (x - 1.25 * r, y - 0.5 * r), (x - 0.4 * r, y - 0.12 * r), (x + 0.4 * r, y - 0.12 * r), (x + 1.25 * r, y - 0.5 * r), (x + 1.5 * r, y - 1.35 * r)],
           closed=True, fill=cloth, color=None)
    c.circle((x, y + 0.85 * r), r, fill=tint(skin, 0.35), color=skin, width=0.7)
    c.path([(x + 1.03 * r * math.cos(math.radians(a)), y + 0.85 * r + 1.03 * r * math.sin(math.radians(a))) for a in range(5, 180, 7)]
           + [(x - 0.45 * r, y + 1.45 * r), (x + 0.45 * r, y + 1.4 * r)], closed=True, fill=hair, color=hair, width=0.5)


def display(c, x, y, value, w=2.1, h=0.78, size="normalsize"):
    """The display of a scale with its middle at (x, y)."""
    c.rounded_rect(x - w / 2 - 0.16, y - h / 2 - 0.16, x + w / 2 + 0.16, y + h / 2 + 0.16, 0.1, fill=tint(STEEL, 0.25), color="ink", width=0.9)
    c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.05, fill="#DDE8D8", color="ink", width=0.6)
    c.text((x, y), r"\strut\texttt{" + value + "}", gap=0, size=size)


def smudge(c, x0, x1, y, h=0.3, color="#DDD5BF"):
    """The place of a number that was rubbed out."""
    c.path([(x0 + (x1 - x0) * i / 20, y + h / 2 * (1 + 0.18 * math.sin(2.3 * i))) for i in range(21)]
           + [(x1 - (x1 - x0) * i / 20, y - h / 2 * (1 + 0.18 * math.sin(1.7 * i))) for i in range(21)], closed=True, fill=color, color=None)


def title(c, x, y, s, color="ink", pos="center", size="footnotesize"):
    c.text((x, y), r"\strut\textbf{" + s + "}", pos=pos, gap=0, size=size, color=color)
