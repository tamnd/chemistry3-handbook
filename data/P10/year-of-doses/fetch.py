#!/usr/bin/env python3
"""The parts of a year of radiation of a mean person in the United States, and seven single doses.

usage:
  python3 -I fetch.py --check  check the two tables by themselves, without the network

The numbers stand in two pictures of https://www.epa.gov/radiation/radiation-sources-and-doses, so a program cannot read them there. We typed them.
"""

import csv
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def rows(name):
    with open(os.path.join(HERE, "extract", name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def main():
    year, single, faults = rows("year.csv"), rows("single.csv"), []
    total = sum(float(r["mSv_in_a_year"]) for r in year)
    medicine = sum(float(r["mSv_in_a_year"]) for r in year if r["group"] == "medicine")
    if len(year) != 11 or abs(total - 6.248) > 1e-9:
        faults.append(f"the eleven parts add up to {total}")
    if round(100 * medicine / total) != 48:
        faults.append("medicine is not 48 percent, as the page says")
    if len(single) != 7 or any(float(r["mSv"]) <= 0 or r["time"] not in ("one year", "one examination") for r in single):
        faults.append("a row of single.csv is wrong")
    print("\n".join(faults) or f"{len(year)} parts and {len(single)} doses, no fault")
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main())
