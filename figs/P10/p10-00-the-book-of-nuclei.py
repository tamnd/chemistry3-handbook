"""P10, Preface, fig:p10-the-book-of-nuclei. The six lines of the book, filled in for the potassium in a person of 70 kg."""

from _p10_00 import FULL, GREY, INK, MOTHER, W, card, figure, math, page, rows_of, table, words

H = 2.75
HALF = next(float(r["half_life_s"]) for r in rows_of("nuclides", "computed.csv") if r["nuclide"] == "potassium-40")
SHARE = math.log(2) / HALF               # of the nuclei, in one second
RATE = 4400                              # decays in one second in a person of 70 kg, ex:dse-own-potassium
N = RATE / SHARE
GAMMAS, SEEN = 0.1066, 1 / 200           # gamma rays for each decay (data/P10/gamma-lines); the counter is invented
CLICKS = RATE * GAMMAS * SEEN
assert f"{SHARE:.2e}" == "1.76e-17" and f"{N:.1e}" == "2.5e+20"
assert round(1000 * N * 39.964 / 6.02214e23) == 17
assert round(CLICKS, 1) == 2.3 and round(600 * CLICKS, -1) == 1410 and round(math.sqrt(600 * CLICKS)) == 38
ROWS = ((r"\textbf{1}", "How many nuclei are there now?", "17 mg of potassium-40", r"$2.5\times10^{20}$"),
        (r"\textbf{2}", "Which share changes in a second?", r"half-life 1.25 billion years", r"$1.76\times10^{-17}$"),
        (r"\textbf{3}", "How many change in a second?", r"line 1 times line 2", "4400"),
        (r"\textbf{4}", "How many does a counter see?", "11 rays from 100, 1 of 200 hits", "2.3"),
        (r"\textbf{5}", "What is the count, with its doubt?", "ten minutes, and a square root", r"1410 $\pm$ 38"),
        (r"\textbf{6}", "What does it prove?", "the gamma ray has 1.46 MeV", "potassium-40"))


@figure("p10-00-the-book-of-nuclei", size=(FULL, H), aspect="auto", kind="map",
        alt="A page of a notebook with six lines, filled in for the potassium in a person of 70 kg. 1, how many nuclei are there now: 17 mg of potassium-40, 2.5 times 10 to the 20. "
            "2, which share changes in a second: half-life 1.25 billion years, 1.76 times 10 to the minus 17. 3, how many change in a second: 4400. "
            "4, how many does an invented counter see: 11 of 100 decays send a gamma ray and 1 of 200 of these hits, so 2.3 in a second. "
            "5, the count with its doubt in ten minutes: 1410 plus or minus 38. 6, what does it prove: the gamma ray has 1.46 MeV, so it is potassium-40.")
def draw(c):
    page(c, FULL, H)
    card(c, 0.05, 0.75, W - 0.05, 6.9, color=MOTHER)
    words(c, 0.4, 6.4, r"\textbf{The book of nuclei}", pos="right", color=MOTHER)
    words(c, W - 0.4, 6.4, "potassium-40 in a person of 70 kg", pos="left", color=INK)
    table(c, (0.35, 0.85, 5.95, 11.1), 5.75, ("", "the question", "how we get it", "the number"), ROWS, step=0.68, right=W - 0.15, left=0.15)
    words(c, W / 2, 0.3, "Not in the book: whether it harms. That question needs a dose, and Chapter 6.", color=GREY)
