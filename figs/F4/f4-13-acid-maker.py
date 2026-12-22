"""F4, Chapter 13, fig:wor-acid-maker. Oxygen in twelve languages, and what the word says. The words are in data/F4/element-names."""

import csv
from pathlib import Path

from _f4_world import CJK, COUNT, MARK, MINUS, PLUS, STRUT, page, tint

from chb.figlib import FULL, figure

FILE = Path(__file__).resolve().parents[2] / "data/F4/element-names/extract/groups.csv"
with open(FILE, newline="", encoding="utf-8") as f:
    GROUP = {r["code"]: (r["name"], r["group"]) for r in csv.DictReader(f) if r["element"] == "oxygen"}
ROWS = (("de", "German", "sour stuff"), ("ru", "Russian", "gives birth to sour"), ("cs", "Czech", "sour"), ("sv", "Swedish", "sour"),
        ("is", "Icelandic", "sour stuff"), ("fi", "Finnish", "acid"), ("lv", "Latvian", "acid"), ("ja", "Japanese", "acid, element"),
        ("da", "Danish", "fire"), ("pl", "Polish", "to smoulder"), ("zh", "Chinese", "to nourish"), ("vi", "Vietnamese", "a borrowed sound"))
WORDS = {k: v[0] for k, v in GROUP.items()} | {"vi": "oxy"}
KIND = {k: v[1] for k, v in GROUP.items()} | {"vi": "borrowed"}
COLOUR = {"acid": COUNT, "fire": MINUS, "life": MARK, "borrowed": PLUS}
assert [KIND[k] for k, *_ in ROWS] == ["acid"] * 8 + ["fire", "fire", "life", "borrowed"]


@figure("f4-13-acid-maker", size=(FULL, 1.95), aspect="auto", kind="drawing",
        alt="Twelve cards with the word for oxygen and its sense. German Sauerstoff, sour stuff. Russian kislorod, gives birth to sour. Czech "
            "kyslik, sour. Swedish syre, sour. Icelandic surefni, sour stuff. Finnish happi, acid. Latvian skabeklis, acid. Japanese, two "
            "signs, acid and element. Danish ilt, fire. Polish tlen, to smoulder. Chinese, one sign, to nourish. Vietnamese oxy, a borrowed sound.")
def acid_maker(c):
    page(c, FULL, 1.95)
    w, h = 3.24, 1.5
    for i, (code, language, says) in enumerate(ROWS):
        x, y = 0.05 + (w + 0.13) * (i % 4), 3.38 - 1.64 * (i // 4)
        colour = COLOUR[KIND[code]]
        c.rounded_rect(x, y, x + w, y + h, 0.1, fill=tint(colour, 0.9), color=colour, width=0.8)
        word = CJK % WORDS[code] if code in ("ja", "zh") else WORDS[code]
        c.text((x + w / 2, y + 1.2), STRUT + language, color="mutedtext")
        c.text((x + w / 2, y + 0.74), STRUT + word, size="large")
        c.text((x + w / 2, y + 0.28), STRUT + says, color=colour)
