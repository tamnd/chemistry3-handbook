#!/usr/bin/env python3
"""The energy behind one kilogram of materials, and what one round of recycling keeps, for Chapter 14 of volume M3.

usage:
  python3 -I fetch.py            print the table in MJ/kg
  python3 -I fetch.py --check    the same, with the numbers of the chapter checked; no network
  python3 -I fetch.py FOLDER     get the four open reports, for a look with your own eyes
"""

import csv
import hashlib
import math
import os
import sys
import time
import urllib.error
import urllib.request
import urllib.robotparser

HERE = os.path.dirname(os.path.abspath(__file__))
BTU, SHORT_TON = 1055.05585262, 907.18474  # J, kg
EPA = "https://www.epa.gov/system/files/documents/2023-12/"
FILES = {
    "warm-packaging.pdf": EPA
    + "warm_containers_packaging_and_non-durable_goods_materials_v16_dec.pdf",
    "warm-construction.pdf": EPA + "warm_construction_materials_v16_dec.pdf",
    "aluminium.pdf": "https://www1.eere.energy.gov/manufacturing/resources/aluminum/pdfs/al_theoretical.pdf",
    "devices.pdf": "https://www.oeko.de/oekodoc/1375/2012-010-en.pdf",
}


def rows(name):
    with open(os.path.join(HERE, "extract", name), encoding="utf-8") as f:
        return list(csv.DictReader(x for x in f if x[0] != "#"))


def energy():
    """MJ for one kilogram, by material, route and source."""
    out = {}
    for r in rows("energy.csv"):
        turn = (
            1 if r["unit"] == "MJ/kg" else BTU / SHORT_TON
        )  # one million Btu is BTU megajoules
        out[r["material"], r["route"], r["source"]] = turn * (
            float(r["process"]) + float(r["transport"] or 0)
        )
    return out


def rod(modulus, density, load=100, sag=0.01, length=0.5, wall=1):
    """A round pole on two supports with the load in the middle: mass in g and stress in MPa."""
    second = load * length**3 / (48 * sag * modulus * 1e9)
    full = 1 - (1 - wall) ** 4
    r = (4 * second / (math.pi * full)) ** 0.25
    return density * 1e6 * math.pi * r * r * (
        1 - (1 - wall) ** 2
    ) * length, load * length * r / (4 * second) / 1e6


def checks():
    e = {(m, w): v for (m, w, s), v in energy().items() if s.startswith("epa")}
    want = {
        "aluminium ingot": (134.6, 5.5),
        "structural steel": (29.2, 15.4),
        "steel cans": (42.1, 18.4),
        "copper wire": (143.0, 120.0),
        "glass": (8.2, 5.4),
        "HDPE": (30.6, 9.0),
        "PET": (33.8, 15.8),
        "polypropylene": (30.1, 10.0),
        "corrugated board": (30.7, 14.6),
        "newspaper": (47.0, 25.6),
        "office paper": (43.0, 23.4),
        "aluminium cans": (215.9, 42.7),
    }
    for name, (new, scrap) in want.items():
        assert (
            abs(e[name, "new"] - new) < 0.051 and abs(e[name, "scrap"] - scrap) < 0.051
        ), name
    assert (
        round(e["PVC", "new"], 1) == 36.6 and round(e["clay bricks", "new"], 1) == 6.0
    )
    poles = {
        "steel": (rod(200, 7.86)[0], 20.1, 3.2),
        "aluminium": (rod(68.3, 2.71)[0], 155, 14.5),
        "tube": (rod(68.3, 2.71, wall=0.1)[0], 155, 4.7),
        "pine": (rod(9.2, 0.46)[0], 8.5, 0.37),
    }
    for name, (grams, one, bill) in poles.items():
        assert abs(grams * one / 1000 - bill) < 0.05, name
    steps = {r["stage"]: 3.6 * float(r["kwh_per_kg"]) for r in rows("stages.csv")}
    assert [
        round(steps[k], 1)
        for k in ("alumina from ore", "carbon blocks", "the electric cell", "casting")
    ] == [28.4, 21.5, 167.5, 5.3]
    assert (
        round(steps["all to the ingot"], 1) == 223.9
        and round(steps["ingot from scrap"], 1) == 10.1
    )
    q = 0.9 * 0.95
    assert [round(q**k, 3) for k in (1, 5, 10)] == [0.855, 0.457, 0.209]
    heat = 8.314462618 * 298.15
    assert round(heat * math.log(1e4) / 114.82 / 1000, 2) == 0.20


def allowed(url):
    p = urllib.robotparser.RobotFileParser()
    host = "/".join(url.split("/")[:3])
    try:
        request = urllib.request.Request(
            host + "/robots.txt", headers={"User-Agent": "textbook-check/1.0"}
        )
        with urllib.request.urlopen(request, timeout=60) as r:
            p.parse(r.read().decode("utf-8", "replace").splitlines())
    except urllib.error.HTTPError as e:
        return e.code == 404
    return p.can_fetch("textbook-check/1.0", url)


def get(folder):
    for name, url in FILES.items():
        path = os.path.join(folder, name)
        if not os.path.exists(path):
            if not allowed(url):
                print(name, "is closed to programs")
                continue
            request = urllib.request.Request(
                url, headers={"User-Agent": "textbook-check/1.0"}
            )
            with (
                urllib.request.urlopen(request, timeout=120) as r,
                open(path, "wb") as f,
            ):
                f.write(r.read())
            time.sleep(5)
        with open(path, "rb") as f:
            print(name, hashlib.sha256(f.read()).hexdigest())


def main():
    checks()
    for (material, route, source), v in energy().items():
        print(f"{material:36s} {route:6s} {v:9.4g} MJ/kg  {source}")


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] != "--check":
        get(sys.argv[1])
    main()
