"""Drawings and numbers shared by the figures of B3 Chapter 6, in centimetres (_b3.page).

    bubble(c, 1.0, 2.0, first_letters(31)[4:], (4, 16), (6, 15))  both strands with an open part and the message on the strand that is read
    lane(c, 0.5, 13.0, 3.0, (4.0, 7.0))                     the same as bars; the message is a line
    polymerase(c, 5.0, 3.0, 3.0, 2.0)                       the machine as a tinted body
    books(c, 1.0, 5.0, "goes in", [("DNA", 1)])             a column of a sum

The words of the text name the strand that has the letters of the message "the printed strand" and the other one "the read strand".
The numbers of the text are computed here once more, and a wrong one stops the figures.
"""

import math

from _b3 import DNA, GREY, PROTEIN, RNA, tint
from _b3_01 import words
from _b3_numbers import PARTNER, piece
from _b3_strand import (
    APART,
    BONE,
    FILL,
    PITCH,
    SIGN,
    base,
    end,
    partner,
    phosphate,
    strand,
    sugar,
)

PRINTED, READ, MACHINE, SIGMA, FACTOR = "#8FA8E3", DNA, PROTEIN, "#B45309", "#4D7C0F"
LEFT, RIGHT_BOX = "TTGACA", "TATAAT"               # the two boxes, near letter -35 and near letter -10
SHARES = (82, 89, 52, 59, 49, 89)                  # percent of the beginnings that have the letter of TATAAT at this place
PLACES = 2 * 4.64e6                                # both strands of E. coli
HUMAN = 6.11e9                                     # both strands of one human set

BEGINNINGS = (                                     # invented: ten beginnings from letter -38 to letter +5
    "CGATTGTCATGAAGCGTCATTTTCGATACAAGCGAGCCAGATC", "TCCTTAACATAGTGCTTTCTCGTCTGTAAAGTTTCCGTACGCC", "ACATCGATCTCTTTTTCAGGGACATTTCCACTGGCCGTGGTCA",
    "CATTTGATTCGGCGGGACGGGGCTCCTAAAATTATGCAAACCC", "CGGTTGCCTAGTCAGGCGCCCCAAAGCATGCTATGAAAAACCC", "CCGTTCACACTAACACCTACTTCCCCTATATTAACCGAGCAAG",
    "AAATGTCCGGGTCATTTACAAGTAAACATCATGCGGAAAAGAA", "GGGTTGAGCTTCGGTCATGCGCAACCTATCATATAGTTTCGAT", "TGACTGTAACCGTAGCGCGGACATTTTACAATCGATACATCAT",
    "AATCTGACACCTCCAGGTATATCCGCTATTCTAGATATAGGTA")
PAGE = (                                           # invented: the page of the paper lab
    "CCGTCGTTGAGTGTATGGCAAGGCAGAGCGGAGGTTCAAGAACAAGAATG", "GCCTTTGTGTAATTTGACATGCTTAAGTGTTGTTTATGGCACGGCGTTGG", "AACTAGAACCCAAATGACTAACTAACCAGGATGAAATGGGCGAGTTTGCA",
    "CCGACTCCTTTGACTAACGCGGCGATTTGGCATATACTACTGCTACCCTA", "TCCTGGTGTCTTTTAGTCGCAACCTGTCTCCACTCATATTAATTCGCTGT", "CTGAGCTGAGGCGTACGTGGACATGCGGGGAGACCAGATGGATGGGCAAT",
    "AGTGAGTGCTCGCCTGGGGGGAGCATGCCTCTCTATAATAACCGGGTGCG", "CAAAACCTATCATTAGATACCCTGGGCCCCCAGCCAACCTTTAGGTGAAC", "GCGCCAAGTCAAATTTTTACAAGTCAAGGACTTTTGTAGATAATACGGTG",
    "GAGGGGCCGATCCACCGGCCATGTCTGAATCGAGCCTGAATGGCGGCTTC", "ATAGCGATAACACAATAGCGATCTAACCTCAGTCTTTGTTATCCTGGTCC", "GGATGAAAGAGCTTTGGCAGAGACTGTATAGGAGTCAGAGCCTTACTCAT")
SEARCH = "TTCCCCCAGTATATAATCCTCGAATGTAGATCGATCTAGC" "CCTCCATTGACTTACGATGCTCACTGTCGTATAATAACGC" "CACCGTCGAGCAGAAGCTTGTTTGACAGTTCGCGAGCCTG"        # invented: the text of a problem


STEPS = {"AA": -0.7, "AC": -1.5, "AG": -1.3, "AU": -0.4, "CA": -1.2, "CC": -1.7, "CG": -1.4, "CU": -0.4, "GA": -1.5, "GC": -2.0, "GG": -2.3, "GU": -1.4, "UA": -0.5,
         "UC": -1.4, "UG": -1.6, "UU": 0.2}           # kcal/mol at 37 degrees and 0.1 mol/L of salt, RNA on DNA (Banerjee 2020)
ENDS = {"a": ("GCGGCC", "UAAU", "GGCCGC", "UUUUUUU"), "b": ("GCGGCC", "UAAU", "GGCCGC", "ACGACUG"), "c": ("GCGGCC", "UAAU", "GCGGCC", "UUUUUUU")}      # invented


def pairs(left, right):
    """The number of pairs when two arms of a message fold onto each other."""
    return sum(PARTNER[a] == b.replace("U", "T") for a, b in zip(left, reversed(right), strict=True))


def tile(c, x, y, a, s=0.36, size="scriptsize"):
    c.rounded_rect(x - s / 2, y - s / 2, x + s / 2, y + s / 2, 0.04, fill=FILL[a], color=BONE, width=0.5)
    words(c, x, y, a, colour=SIGN[a], size=size)


def hairpin(c, x, y, left, loop, right, tail, s=0.42, bars=True, start=2, apart=1.5):
    """The end of a message with an upright arm; (x, y) is the first letter of the tail. Gives the x of the letters of the tail."""
    a, b = x - s - apart * s, x - s
    n = len(left)
    c.path([(a - (start + 1.6) * s, y), (a - s, y), (a, y + s), (a, y + n * s)], color=RNA, width=1.8)
    top = y + (n + 1) * s
    ring = [((a + b) / 2 + 0.95 * apart * s * math.cos(t), top + 1.05 * s + 0.95 * apart * s * math.sin(t)) for t in (math.pi * (1.22 - 1.44 * k / (len(loop) - 1)) for k in range(len(loop)))]
    c.path([(a, y + n * s), *ring, (b, y + n * s)], color=RNA, width=1.8)
    c.path([(b, y + n * s), (b, y + s), (x, y), (x + (len(tail) - 1) * s, y)], color=RNA, width=1.8)
    for k in range(n):
        v = y + (k + 1) * s
        if bars and PARTNER[left[k]] == right[n - 1 - k].replace("U", "T"):
            c.segment((a, v), (b, v), color=BONE, width=1.4)
        tile(c, a, v, left[k])
        tile(c, b, v, right[n - 1 - k])
    for q, letter in zip(ring, loop, strict=True):
        tile(c, *q, letter)
    out = [x + k * s for k in range(len(tail))]
    for u, letter in zip(out, tail, strict=True):
        tile(c, u, y, letter)
    end(c, a - (start + 1.6) * s, y, "5", "left")
    return out


def double(c, pts, colour=READ, width=4.2):
    """DNA from far away: one line with a pale core, so that it still has two strands."""
    curve(c, pts, colour, width)
    curve(c, pts, "#DCE4F7", 0.4 * width)


def bead(c, x, y, r=0.62, colour="#9CA3AF"):
    """A bead of protein with 1.67 turns of DNA; its thread comes in at the lower left and goes out at the lower right."""
    c.circle((x, y), r, fill=tint(colour, 0.35), color=colour, width=1.0)
    t0, t1 = math.radians(-120), math.radians(-120 - 1.67 * 360)
    way = [(x + (r + 0.05 + 0.26 * k / 90) * math.cos(t0 + (t1 - t0) * k / 90), y + (r + 0.05 + 0.26 * k / 90) * math.sin(t0 + (t1 - t0) * k / 90)) for k in range(91)]
    c.path(way, color=READ, width=3.4)
    c.path(way, color="#DCE4F7", width=1.3)
    return way


def fit(a, b):
    return sum(x == y for x, y in zip(a, b, strict=True))


def both(text, k):
    """The letters that fit when the pair of boxes, 17 letters apart, begins at letter k of a text (from 1)."""
    return fit(text[k - 1:k + 5], LEFT), fit(text[k + 22:k + 28], RIGHT_BOX)


def points(six):
    """The points of six letters: a tenth of the share, rounded, for each letter that fits."""
    return sum(round(s / 10) for a, b, s in zip(six, RIGHT_BOX, SHARES, strict=True) if a == b)


def chance(n, places=PLACES):
    """The places at which n fixed letters stand by chance."""
    return places / 4 ** n


assert [sum(r[26 + k] == RIGHT_BOX[k] for r in BEGINNINGS) for k in range(6)] == [8, 9, 5, 6, 5, 9]
assert [sum(r[3 + k] == LEFT[k] for r in BEGINNINGS) for k in range(6)] == [8, 8, 7, 6, 6, 5]
assert all(len(r) == 50 for r in PAGE) and both(PAGE[3], 10) == (5, 5) and both(PAGE[8], 16) == (5, 5)
assert sum(both(r, k)[1] >= 4 for r in PAGE for k in range(1, 23)) == 12
assert len(SEARCH) == 120 and both(SEARCH, 47) == (5, 6) and max(sum(both(SEARCH, k)) for k in range(1, 93) if k != 47) == 6
assert [points(s) for s in ("TATACT", "AATAAC", "TACGTT", RIGHT_BOX)] == [37, 25, 26, 42]
assert [pairs(v[0], v[2]) for v in ENDS.values()] == [6, 6, 2] and pairs("GGCCGC", ENDS["c"][2]) == 6
assert 40 < -4.184 * (sum(STEPS["GGAGAGGUA"[k:k + 2]] for k in range(8)) + 2.0) < 43 and round(4.184 * (8 * STEPS["UU"] + 2.6)) == 18
assert round(chance(6)) == 2266 and round(chance(12), 2) == 0.55 and round(chance(17, HUMAN), 2) == 0.36


def first_letters(n):
    """The first letters of the gene of insulin, which are the first letters of its message."""
    return piece("exon 1")[:n]


def bubble(c, x, y, top, gap, hybrid, pitch=0.44, width=0.36, size="scriptsize", tail=None, lift=0.72, sink=0.5, names=True, body=True, tint_body=0.86):
    """Both strands with an open part. top is the printed strand from 5' to 3'; the numbers of gap (first and last, from 0) are open,
    and those of hybrid bear the message. tail is the place where the 5' end of the message hangs. (x, y) is the first sugar of the
    strand that is read. Gives the height of the message."""
    a, b = gap
    h0, h1 = hybrid
    if not a <= h0 < h1 <= b:
        raise ValueError("the message lies outside the bubble")
    m = y - sink + APART
    at = [x + k * pitch for k in range(len(top))]
    if body:
        polymerase(c, (at[a] + at[b]) / 2, y + 0.5 * APART + 0.1, (b - a + 3.6) * pitch, 3.9, tint_body)
    tx, ty = tail or (x + 0.3, y + APART + 1.35)
    p, q = (at[h0] - pitch / 2, m), (at[a] - 0.4 * pitch, y + APART + 0.9)
    way = [((1 - t) ** 3 * p[0] + 3 * t * (1 - t) ** 2 * (p[0] - 0.9) + 3 * t * t * (1 - t) * (q[0] + 0.7) + t ** 3 * q[0],
            (1 - t) ** 3 * p[1] + 3 * t * (1 - t) ** 2 * p[1] + 3 * t * t * (1 - t) * (q[1] - 0.1) + t ** 3 * q[1]) for t in (k / 20 for k in range(21))]
    c.path([*way, (tx, ty)], color=RNA, width=2.6)

    def open_by(k, d):
        return d if a < k < b else 0.55 * d if k in (a, b) else 0
    strand(c, x, y, partner(top), True, "right", pitch, shifts={k: open_by(k, -sink) for k in range(len(top))}, width=width, size=size)
    strand(c, x, y + APART, top, False, "left", pitch, shifts={k: open_by(k, lift) for k in range(len(top))}, width=width, size=size)
    strand(c, at[h0], m, top[h0:h1 + 1].replace("T", "U"), False, "left", pitch, ends=False, width=width, size=size)
    end(c, at[h1] + 0.16, m, "3", "right")
    end(c, tx, ty, "5", "left")
    if names:
        words(c, at[-1] + 0.3, y + APART + 0.62, "printed strand", "left", "mutedtext")
        words(c, at[-1] + 0.3, y - 0.6, "read strand", "left", "mutedtext")
    return m


def polymerase(c, x, y, w, h, pale=0.86, colour=MACHINE):
    """The machine: a body with a tint. (x, y) is its middle."""
    n = 60
    c.polygon([(x + w / 2 * math.copysign(abs(math.cos(t)) ** 0.55, math.cos(t)), y + h / 2 * math.copysign(abs(math.sin(t)) ** 0.7, math.sin(t))) for t in (2 * math.pi * k / n for k in range(n))],
              fill=tint(colour, pale), color=tint(colour, 0.45), width=1.0)


def lane(c, x0, x1, y, gap=None, message=None, half=0.16, wide=0.55, width=3.0, rungs=True, tail=(-1.0, 1.0), ends=False):
    """DNA as two bars, the printed strand above. gap is the open part (from, to), and message says where the paired part of the
    message begins and ends; its older part goes up to the left by tail."""
    def way(s):
        if not gap:
            return [(x0, y + s * half), (x1, y + s * half)]
        a, b = gap
        return [(x0, y + s * half), (a, y + s * half), (a + 0.3, y + s * wide), (b - 0.3, y + s * wide), (b, y + s * half), (x1, y + s * half)]
    if rungs:
        n = max(1, round((x1 - x0) / 0.2))
        for k in range(n):
            u = x0 + (x1 - x0) * (k + 0.5) / n
            if not gap or not gap[0] < u < gap[1]:
                c.segment((u, y - half), (u, y + half), color="#B6BCC4", width=0.9)
    if message:
        a, b = message
        v = y - wide + 0.3
        for k in range(max(1, round((b - a) / 0.2))):
            u = a + (b - a) * (k + 0.5) / max(1, round((b - a) / 0.2))
            c.segment((u, y - wide), (u, v), color="#B6BCC4", width=0.9)
        c.path([(a + tail[0], y + tail[1]), (a + 0.35 * tail[0], y + 0.75 * tail[1]), (a - 0.12, v + 0.12), (a, v), (b, v)], color=RNA, width=width)
    c.path(way(1), color=PRINTED, width=width)
    c.path(way(-1), color=READ, width=width)
    if ends:
        end(c, x0, y + half + 0.06, "5", "left")
        end(c, x0, y - half - 0.06, "3", "left")
        end(c, x1, y + half + 0.06, "3", "right")
        end(c, x1, y - half - 0.06, "5", "right")


def curve(c, points_, colour=RNA, width=2.6, dash="solid"):
    """A smooth thread through the points."""
    out = []
    p = [points_[0], *points_, points_[-1]]
    for k in range(1, len(p) - 2):
        for i in range(8):
            t = i / 8
            out.append(tuple(0.5 * (2 * p[k][d] + (p[k + 1][d] - p[k - 1][d]) * t + (2 * p[k - 1][d] - 5 * p[k][d] + 4 * p[k + 1][d] - p[k + 2][d]) * t * t
                                    + (3 * p[k][d] - p[k - 1][d] - 3 * p[k + 1][d] + p[k + 2][d]) * t ** 3) for d in (0, 1)))
    c.path([*out, points_[-1]], color=colour, width=width, dash=dash)


def mono(c, x, y, text, pitch, inks=None, size=None):
    """Letters of a text in columns; inks gives the colour of a letter by its number, from 0."""
    for k, a in enumerate(text):
        c.text((x + k * pitch, y), r"\strut " + (r"\textbf{" + a + "}" if inks and k in inks else a), color=(inks or {}).get(k, "ink"), gap=0, **({"size": size} if size else {}))


def field(c, x0, x1, y, colour, h=0.42, pale=0.78):
    c.rounded_rect(x0, y - h / 2, x1, y + h / 2, 0.06, fill=tint(colour, pale), color=None)


__all__ = ["APART", "BEGINNINGS", "ENDS", "FACTOR", "GREY", "HUMAN", "LEFT", "MACHINE", "PAGE", "PITCH", "PLACES", "PRINTED", "READ", "RIGHT_BOX", "RNA", "SEARCH", "SHARES", "SIGMA", "STEPS", "base", "bead", "both", "bubble", "chance", "curve", "double", "field", "first_letters", "fit", "hairpin", "lane", "mono", "pairs", "phosphate", "points", "polymerase", "sugar", "tile"]
