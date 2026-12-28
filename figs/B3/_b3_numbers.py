"""The shared numbers of B3: Tables A to F and H of Section 3.2 of docs/plan/volumes/B3.md, and the gene of insulin from
data/B3/insulin-gene. A figure takes its number from here, so that a corrected value changes on every page. Correct a number
here and in the plan in the same pull request, and say from which source.

    gene()                       the 1431 letters                 piece("exon 2")      its letters
    message()                    the 465 letters, with T for U    text()               the 333 from ATG to TAG
    place("intron 2")            (426, 1212), counted from 1      protein()            the 110 amino acids
    step("CA"), hold("AATT")     kJ/mol at 37 degrees C           melting("AGCC...")   degrees C
    share(8.0)                   how often a partner that is worse by 8 kJ/mol is there

Run the file by itself: it computes each table again and compares it with the plan. "OPEN" marks a number for which nobody has
read a source yet (Section 10.3 of the plan): a page does not print it before somebody has.
"""

import csv
import math
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "data" / "B3" / "insulin-gene" / "extract"
R = 8.314462618e-3                                # kJ/(mol K)
CALORIE = 4.184
ROOM, BODY = 298.15, 310.15                       # K

# Table A: masses in g/mol
MASS = {"the whole chain": 11981.0, "proinsulin": 9388.5, "chain B": 3429.9, "chain A": 2383.7, "insulin": 5807.6}

# Table B
RISE, TURN, WIDTH, PAIR_MASS = 0.332, 10.5, 2.0, 617.0           # nm, pairs in a turn, nm, g/mol
STIFF = 50.0                                                      # nm; Geggier 2011 has 47.7 to 48.5 at 25 degrees C
LETTERS = {"E. coli": 4.64e6, "human, one set": 3.055e9, "human, two sets": 6.2e9, "phage lambda": 48502, "phage phiX174": 5386}

# Table C: enthalpy in kcal/mol and entropy in cal/(mol K) of the ten steps, SantaLucia 1998, as in B1 Chapter 12; 1 mol/L of salt
STEPS = {"AA": (-7.9, -22.2), "AT": (-7.2, -20.4), "TA": (-7.2, -21.3), "CA": (-8.5, -22.7), "GT": (-8.4, -22.4), "CT": (-7.8, -21.0),
         "GA": (-8.2, -22.2), "CG": (-10.6, -27.2), "GC": (-9.8, -24.4), "GG": (-8.0, -19.9)}
END_GC, END_AT, PALINDROME, SALT = (0.1, -2.8), (2.3, 4.1), -1.4, 0.368

# Table D: errors for one letter; for the ribosome for one word. The first three are OPEN
ERRORS = {"fit in the pocket": 1e-5, "after the second look": 1e-7, "after the repair": 1e-10, "E. coli, one copying": 2.2e-10,
          "a child of two parents": 1.2e-8, "a message in E. coli": 4.6e-5}
RIBOSOME = (1e-4, 1e-3)

# Table F: letters or amino acids in a second. Transcription: 40 to 80, Milo and Phillips 2015; the pore is OPEN
SPEEDS = {"copying in E. coli": 1000, "copying in a human cell": 50, "transcription in E. coli": 50, "ribosome of E. coli": 20, "strand through a pore": 400}

# Table H: the only two primers of the volume, and their place in the gene
TO_THE_RIGHT, TO_THE_LEFT = ("AGCCTTTGTGAACCAACACC", 307, 326), ("AGGGAGCAGATGCTGGTAC", 1312, 1330)

PARTNER = dict(zip("ACGTU", "TGCAA", strict=True))
CODE = dict(zip((a + b + c for a in "TCAG" for b in "TCAG" for c in "TCAG"), "FFLLSSSSYY**CC*WLLLLPPPPHHQQRRRRIIIMTTTTNNKKSSRRVVVVAAAADDEEGGGG", strict=True))
START, STOP = 239, 1358                           # the first letter of ATG and the last letter of TAG in the gene


def other(text):
    """The other strand of a piece of DNA, written from its own 5' end."""
    return "".join(PARTNER[a] for a in reversed(text))


def gene():
    """The gene of insulin: 1431 letters, as the strand that has the letters of the message."""
    return (DATA / "gene.txt").read_text(encoding="utf-8").replace("\n", "")


def pieces():
    """The five pieces in their order: name -> (first letter, last letter), counted from 1."""
    with open(DATA / "pieces.csv", newline="", encoding="utf-8") as f:
        return {r["piece"]: (int(r["first"]), int(r["last"])) for r in csv.DictReader(f)}


def place(name):
    return pieces()[name]


def piece(name):
    first, last = place(name)
    return gene()[first - 1:last]


def message():
    """The three exons in one text of 465 letters, with T for U."""
    return "".join(piece(name) for name in pieces() if name.startswith("exon"))


def in_message(n):
    """The place in the message of letter n of the gene, or None when the letter lies in an intron."""
    before = 0
    for name, (first, last) in pieces().items():
        if name.startswith("exon"):
            if first <= n <= last:
                return before + n - first + 1
            before += last - first + 1
    return None


def text():
    """The 333 letters from the start word to the stop word."""
    return message()[in_message(START) - 1:in_message(STOP)]


def words(letters):
    """The amino acids of a text, word by word from its first letter; * is a stop word."""
    letters = letters.replace("U", "T")
    return "".join(CODE[letters[i:i + 3]] for i in range(0, len(letters) - 2, 3))


def protein():
    return words(text()).rstrip("*")


def _pair_step(two):
    return STEPS[two] if two in STEPS else STEPS[other(two)]


def step(two, kelvin=BODY):
    """What one step of two neighbours is worth in kJ/mol, in 1 mol/L of salt."""
    h, s = _pair_step(two)
    return CALORIE * (h - kelvin * s / 1000)


def helix(letters):
    """Enthalpy in kcal/mol and entropy in cal/(mol K) of a free helix with its ends, in 1 mol/L of salt."""
    ends = [END_GC if a in "GC" else END_AT for a in (letters[0], letters[-1])]
    parts = [_pair_step(letters[i:i + 2]) for i in range(len(letters) - 1)] + ends
    return sum(p[0] for p in parts), sum(p[1] for p in parts) + (PALINDROME if letters == other(letters) else 0)


def hold(letters, kelvin=BODY):
    """The Gibbs energy of a free helix with its ends in kJ/mol, in 1 mol/L of salt. Negative when it holds."""
    h, s = helix(letters)
    return CALORIE * (h - kelvin * s / 1000)


def melting(letters, strands=1e-6, salt=0.05):
    """The melting temperature in degrees C for strands in mol/L and singly charged salt in mol/L."""
    h, s = helix(letters)
    s += SALT * (len(letters) - 1) * math.log(salt)
    return 1000 * h / (s + R / CALORIE * 1e6 * math.log(strands / (1 if letters == other(letters) else 4)) / 1000) - 273.15


def share(worse, kelvin=BODY):
    """The share of a wrong partner whose Gibbs energy is worse by so many kJ/mol, divided by that of the right one."""
    return math.exp(-worse / R / kelvin)


def changes():
    """Table E: (all changes of one letter in the 61 words, silent ones by the place of the letter, changes to a stop word)."""
    every, silent, stop = 0, [0, 0, 0], 0
    for word, amino in CODE.items():
        if amino == "*":
            continue
        for k in range(3):
            for a in "TCAG".replace(word[k], ""):
                new = CODE[word[:k] + a + word[k + 1:]]
                every += 1
                silent[k] += new == amino
                stop += new == "*"
    return every, silent, stop


def check():
    """Each table of the plan again. Raises when a number is not the one of the plan."""
    g = gene()
    sizes = [last - first + 1 for first, last in pieces().values()]
    assert (len(g), sizes, len(message()), len(text()), len(protein())) == (1431, [42, 179, 204, 787, 219], 465, 333, 110)
    assert (in_message(START) - 1, len(message()) - in_message(STOP)) == (59, 73)
    assert abs(MASS["chain B"] + MASS["chain A"] - 6 * 1.008 - MASS["insulin"]) < 0.06
    want = {"AA": -4.25, "AT": -3.65, "TA": -2.48, "CA": -6.11, "GT": -6.08, "CT": -5.38, "GA": -5.50, "CG": -9.05, "GC": -9.34, "GG": -7.65}
    assert all(abs(step(k) - v) < 0.006 for k, v in want.items())
    assert changes() == (549, [8, 0, 126], 23)
    for (letters, first, last), strand, tm in ((TO_THE_RIGHT, g, 57.2), (TO_THE_LEFT, None, 57.3)):
        there = g[first - 1:last] if strand else other(g[first - 1:last])
        assert there == letters and abs(melting(letters) - tm) < 0.06
        assert g.count(letters) + g.count(other(letters)) == 1
    long = TO_THE_LEFT[2] - TO_THE_RIGHT[1] + 1
    assert (long, in_message(TO_THE_LEFT[2]) - in_message(TO_THE_RIGHT[1]) + 1) == (1024, 237)
    assert abs(LETTERS["human, two sets"] * RISE * 1e-9 - 2.06) < 0.005 and abs(LETTERS["E. coli"] * RISE * 1e-6 - 1.54) < 0.005
    assert abs(hold("AATT") + 1.7) < 0.05 and abs(R * BODY * math.log(10) - 5.94) < 0.005


if __name__ == "__main__":
    check()
    print(f"all tables agree with the plan; AATT {hold('AATT'):.2f} kJ/mol; a partner that is worse by 5.94 kJ/mol is there {share(5.94):.3f} times as often")
