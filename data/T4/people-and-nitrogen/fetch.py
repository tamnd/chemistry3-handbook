"""Fetch the source of the data set people-and-nitrogen, compare the tables, and check the numbers of the chapter "Nitric Acid and Fertilizer".

Four charts of Our World in Data: people with and without nitrogen from a works, fertilizer, use of nitrogen, protein of the feed.

usage:
  python3 -I fetch.py DIR          download the tables to DIR and compare them with extract/
  python3 -I fetch.py DIR --write  the same, and write extract/ again
  python3 -I fetch.py --check      check the numbers of the chapter only, without the network
  python3 -I fetch.py --show       print the numbers too

The source grows each year, so a new download can differ from the tables of 2026-12-28.
"""

import csv
import hashlib
import io
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
CHART = "https://ourworldindata.org/grapher/"
FILES = {"fed.csv": CHART + "world-population-with-and-without-fertilizer.csv", "fertilizer.csv": CHART + "fertilizer-use-nutrient.csv",
         "use.csv": CHART + "nitrogen-use-efficiency.csv", "protein.csv": CHART + "protein-efficiency-of-meat-and-dairy-production.csv"}
COUNTRIES = ("Brazil", "China", "Denmark", "Ethiopia", "France", "India", "Nigeria", "United Kingdom", "United States", "Vietnam")

faults = []


def tables(out):
    """The three tables of extract/ from the four files."""
    def rows(name):
        with open(os.path.join(out, name), encoding="utf-8") as f:
            return list(csv.DictReader(f))
    fed = {int(r["Year"]): r for r in rows("fed.csv") if r["Entity"] == "World"}
    fertilizer = {int(r["Year"]): r["Nitrogen"] for r in rows("fertilizer.csv") if r["Entity"] == "World"}
    world = [["year", "people", "fed_with_works_nitrogen", "fertilizer_nitrogen_t"]]
    for y in sorted(set(fed) | set(fertilizer)):
        r = fed.get(y, {})
        world.append([y, r.get("Total population", ""), r.get("Population fed by synthetic nitrogen fertilizers", ""), fertilizer.get(y, "")])
    use = [["country", "year", "use_efficiency_percent"]]
    use += [[r["Entity"], r["Year"], r["Nitrogen use efficiency"]] for r in rows("use.csv") if r["Entity"] in COUNTRIES]
    kept = [["product", "protein_kept_percent"]]
    kept += [[r["Entity"], r["Protein feed conversion efficiency (Alexander et al. (2016))"]] for r in rows("protein.csv")]
    return {"world.csv": world, "use-efficiency.csv": use, "protein-kept.csv": kept}


# One hectare of the world's fields in kg of nitrogen: (fertilizer, harvest), and the use efficiency (wangnitrogen2026 in refs/)
HECTARE = {1961: (9, 15, 0.45), 2021: (67, 46, 0.45)}
FROM_FIELDS = 0.85                                      # the share of our protein nitrogen that comes from fields (ritchie2017, Smil)


def numbers():
    """Every number of the chapter that comes from the tables, by name."""
    world = {int(r["year"]): r for r in csv.DictReader(io.StringIO(ours("world.csv")))}
    out = {}
    for y in (1900, 1950, 1961, 2000, 2008, 2020, 2021, 2023):
        people, fed = float(world[y]["people"]), float(world[y]["fed_with_works_nitrogen"])
        out[f"people {y}, billion"], out[f"fed {y}, billion"], out[f"fed {y}, percent"] = people / 1e9, fed / 1e9, 100 * fed / people
        if world[y]["fertilizer_nitrogen_t"]:
            t = float(world[y]["fertilizer_nitrogen_t"])
            out[f"fertilizer {y}, million t"], out[f"fertilizer {y}, kg a head"] = t / 1e6, 1000 * t / people
    out["fertilizer 2023 over 1961"] = out["fertilizer 2023, million t"] / out["fertilizer 1961, million t"]
    out["people 2023 over 1961"] = out["people 2023, billion"] / out["people 1961, billion"]
    use = list(csv.DictReader(io.StringIO(ours("use-efficiency.csv"))))
    for c in COUNTRIES:
        for a, b in ((1961, 1965), (2010, 2014)):
            v = [float(r["use_efficiency_percent"]) for r in use if r["country"] == c and a <= int(r["year"]) <= b]
            out[f"use {c} {a}-{b}"] = sum(v) / len(v)
    kept = {r["product"]: float(r["protein_kept_percent"]) for r in csv.DictReader(io.StringIO(ours("protein-kept.csv")))}
    out["bread of 45"] = 45 * 0.75
    for k, v in kept.items():
        out[f"{k} of 45"] = 45 * v / 100 * 0.75
    for y, (bag, harvest, use_) in HECTARE.items():
        given = harvest / use_
        out[f"given {y}, kg"], out[f"bag in given {y}, percent"] = given, 100 * bag / given
        out[f"estimate {y}, percent"] = 100 * bag / given * FROM_FIELDS
        out[f"estimate {y}, billion"] = bag / given * FROM_FIELDS * out[f"people {y}, billion"]
    return out


PRINTED = {"people 1900, billion": "1.63", "people 1950, billion": "2.49", "people 2000, billion": "6.17", "people 2020, billion": "7.89", "people 2023, billion": "8.09",
           "people 1961, billion": "3.06", "people 2021, billion": "7.95", "fed 1950, billion": "0.20", "fed 2000, billion": "2.72", "fed 2020, billion": "3.79", "fed 2023, billion": "3.88",
           "fed 1961, billion": "0.43", "fed 2021, billion": "3.82", "fed 1950, percent": "8", "fed 2000, percent": "44", "fed 2020, percent": "48", "fertilizer 1961, million t": "11.5",
           "fertilizer 2023, million t": "112", "fertilizer 1961, kg a head": "3.7", "fertilizer 2023, kg a head": "13.8", "fertilizer 2023 over 1961": "9.8", "people 2023 over 1961": "2.6",
           "use China 1961-1965": "67", "use China 2010-2014": "30", "use Denmark 1961-1965": "41", "use Denmark 2010-2014": "68", "use Vietnam 1961-1965": "36", "use Vietnam 2010-2014": "31",
           "use Nigeria 1961-1965": "123", "use Nigeria 2010-2014": "85", "bread of 45": "33.8", "Poultry of 45": "6.6", "Pork of 45": "2.9", "Beef of 45": "1.3", "given 1961, kg": "33",
           "given 2021, kg": "102", "bag in given 1961, percent": "27", "bag in given 2021, percent": "66", "estimate 1961, percent": "23", "estimate 2021, percent": "56",
           "estimate 1961, billion": "0.70", "estimate 2021, billion": "4.4"}


def text(name, table):
    """One table as the text of a CSV file."""
    out = io.StringIO()
    w = csv.writer(out, lineterminator="\n")
    w.writerows(table)
    return out.getvalue()


def ours(name):
    with open(os.path.join(HERE, "extract", name), encoding="utf-8") as f:
        return f.read()


def check(show=False):
    got = numbers()
    for name, value in got.items():
        if show:
            print(f"{name:44} {value:12.4f}")
    for name, words in PRINTED.items():
        digits = len(words.partition(".")[2])
        if name not in got or abs(got[name] - float(words)) > 0.5001 * 10 ** -digits:
            faults.append(name)
            print(f"fault: {name} is {got.get(name)}, the chapter prints {words}")
    print(f"{len(got)} numbers were computed, {len(PRINTED)} of them compared with the chapter")


def fetch(out, write=False):
    os.makedirs(out, exist_ok=True)
    for name, url in FILES.items():
        path = os.path.join(out, name)
        if not os.path.exists(path):
            request = urllib.request.Request(url, headers={"User-Agent": "chemistry3 data check"})
            with urllib.request.urlopen(request, timeout=300) as r, open(path, "wb") as f:
                f.write(r.read())
        with open(path, "rb") as f:
            print(name, hashlib.sha256(f.read()).hexdigest())
    for name, table in tables(out).items():
        new = text(name, table)
        if write:
            with open(os.path.join(HERE, "extract", name), "w", encoding="utf-8") as f:
                f.write(new)
        elif new != ours(name):
            faults.append(name)
            print("the source has changed:", name)


if __name__ == "__main__":
    if len(sys.argv) not in (2, 3):
        sys.exit(__doc__)
    if not sys.argv[1].startswith("--"):
        fetch(sys.argv[1], write=sys.argv[-1] == "--write")
    check(show=sys.argv[1] == "--show")
    sys.exit(1 if faults else 0)
