#!/usr/bin/env python3
"""The check of elements.yaml, and its comparison with the sources.

usage:
  python tools/elements.py check       the file alone: no network
  python tools/elements.py compare     the file against the tables of the CIAAW and against Wikidata

`check` needs PyYAML. It fails when an element is missing or is there twice, a field is missing or unknown, a weight does not agree with its abridged value, a configuration does not have as many electrons as the element, or a Vietnamese name is not that of docs/languages.md.

`compare` makes three requests. It prints each difference and fails when there is one.
"""

import argparse
import csv
import html
import io
import pathlib
import re
import sys
import urllib.parse
import urllib.request
from decimal import Decimal

import yaml

FILE = pathlib.Path(__file__).resolve().parent.parent / "elements.yaml"
NEED = ("number", "symbol", "name_en", "name_vi_element", "name_vi_compound", "period", "configuration")
MORE = ("name_vi_old", "group", "weight")
KEPT = {"Au": "vàng", "Ag": "bạc", "Cu": "đồng", "Pb": "chì", "Fe": "sắt", "Al": "nhôm", "Zn": "kẽm", "S": "lưu huỳnh", "Sn": "thiếc", "N": "nitơ", "Na": "natri", "K": "kali", "Hg": "thuỷ ngân"}
NOBLE = {"He": 2, "Ne": 10, "Ar": 18, "Kr": 36, "Xe": 54, "Rn": 86}
ROOM = {"s": 2, "p": 6, "d": 10, "f": 14}
SUBSHELL = re.compile(r"([1-7])([spdf])(\d+)")
CIAAW = "https://www.ciaaw.org/atomic-weights.htm"
ABRIDGED = "https://www.ciaaw.org/abridged-atomic-weights.htm"
WIKIDATA = "https://query.wikidata.org/sparql"
QUERY = """SELECT ?z ?sym ?en ?conf WHERE { ?i wdt:P31 wd:Q11344; wdt:P1086 ?z; wdt:P246 ?sym; rdfs:label ?en. FILTER(?z < 119 && lang(?en) = "en") OPTIONAL { ?i wdt:P8000 ?conf } }"""
SUPERSCRIPT = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹", "0123456789")


def shells(text):
    """The core and the subshells of a configuration: "[He] 2s2 2p1" gives ("He", {("2", "s"): 2, ("2", "p"): 1})."""
    core, _, rest = text.rpartition("]")
    return core.lstrip("["), {(n, l): int(k) for n, l, k in SUBSHELL.findall(rest)}


def electrons(text):
    core, sub = shells(text)
    return NOBLE.get(core, 0) + sum(sub.values())


def check(data):
    """The problems of the records."""
    out = []
    if [e.get("number") for e in data] != list(range(1, 119)):
        out.append("the numbers are not 1 to 118 in their order")
    for field in ("symbol", "name_en"):
        seen = [e.get(field) for e in data]
        out += [f"{field} {x} is there twice" for x in sorted({str(x) for x in seen if seen.count(x) > 1})]
    for e in data:
        who = f"{e.get('number')} {e.get('symbol')}"
        lost = [f for f in NEED if not e.get(f)]
        if lost:
            out.append(f"{who}: no {', no '.join(lost)}")
            continue
        out += [f"{who}: the unknown field {f}" for f in e if f not in NEED + MORE]
        if e["name_vi_element"] != KEPT.get(e["symbol"], e["name_en"]):
            out.append(f"{who}: the Vietnamese name of the element is {KEPT.get(e['symbol'], e['name_en'])}")
        if e["name_vi_compound"] != e["name_en"]:
            out.append(f"{who}: the name in compounds is {e['name_en']}")
        if electrons(e["configuration"]) != e["number"]:
            out.append(f"{who}: the configuration {e['configuration']} has {electrons(e['configuration'])} electrons")
        out += [f"{who}: {n}{l} has no room for {k} electrons" for (n, l), k in shells(e["configuration"])[1].items() if k > ROOM[l]]
        if ("group" in e) == (57 <= e["number"] <= 71 or 89 <= e["number"] <= 103):
            out.append(f"{who}: the elements 57 to 71 and 89 to 103 have no group, and all others have one")
        w = e.get("weight")
        if w is None:
            continue
        short, spread = Decimal(w["abridged"]), Decimal(w["abridged_uncertainty"])
        if "interval" in w:
            low, high = map(Decimal, w["interval"])
        else:
            low, high = Decimal(w["value"]) - Decimal(w["uncertainty"]), Decimal(w["value"]) + Decimal(w["uncertainty"])
        if not (low < high and short - spread <= low and high <= short + spread):
            out.append(f"{who}: the abridged weight {short} ± {spread} does not cover {low} to {high}")
    return out


def get(url, query=None):
    if query:
        url += "?" + urllib.parse.urlencode({"query": query})
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (compatible; element-table-check)", "Accept": "text/csv" if query else "text/html"})
    with urllib.request.urlopen(req, timeout=90) as r:
        return r.read().decode("utf-8", "replace")


def table(page):
    """The rows of a table of the CIAAW, by number: [number, symbol, name, weight, notes...], with no spaces in the weight."""
    out = {}
    for row in re.findall(r"<tr[^>]*>(.*?)</tr>", html.unescape(page), re.S):
        cells = [re.sub(r"<[^>]*>", "", c).replace("\xa0", " ").strip() for c in re.findall(r"<td[^>]*>(.*?)(?=<td|$)", row, re.S)]
        if len(cells) >= 4 and cells[0].isdigit():
            out[int(cells[0])] = cells[:3] + [cells[3].replace(" ", "")] + [n for c in cells[4:] for n in c.split()]
    return out


def shown(w):
    """The weight of a record as the two tables of the CIAAW print it."""
    if w is None:
        return "\u2014", "\u2014"
    if "interval" in w:
        full = f"[{w['interval'][0]},{w['interval'][1]}]"
    else:
        places = -Decimal(w["value"]).as_tuple().exponent
        full = f"{w['value']}({int(Decimal(w['uncertainty']).scaleb(places))})"
    return full, f"{w['abridged']}±{w['abridged_uncertainty']}"


def compare(data):
    """The differences between the records and the sources."""
    full, short = table(get(CIAAW)), table(get(ABRIDGED))
    out = [f"the table of {url} has {len(t)} elements" for url, t in ((CIAAW, full), (ABRIDGED, short)) if len(t) != 118]
    wiki = {}
    for r in csv.DictReader(io.StringIO(get(WIKIDATA, QUERY))):
        wiki.setdefault(int(float(r["z"])), []).append(r)
    for e in data:
        z, who = e["number"], f"{e['number']} {e['symbol']}"
        a, b = shown(e.get("weight"))
        notes = (e.get("weight") or {}).get("notes", [])
        for what, mine, theirs in (("symbol", e["symbol"], full[z][1]), ("name", e["name_en"], full[z][2]), ("weight", a, full[z][3]), ("notes", notes, full[z][4:]), ("abridged weight", b, short[z][3])):
            if mine != theirs:
                out.append(f"{who}: the {what} is {mine}, and the CIAAW has {theirs}")
        rows = wiki.get(z, [])
        if not any((r["sym"], r["en"]) == (e["symbol"], e["name_en"]) for r in rows):
            out.append(f"{who}: Wikidata has the names {sorted({(r['sym'], r['en']) for r in rows})}")
        theirs = {r["conf"].translate(SUPERSCRIPT) for r in rows}
        if not any(shells(c) == shells(e["configuration"]) for c in theirs):
            out.append(f"{who}: the configuration is {e['configuration']}, and Wikidata has {sorted(theirs)}")
    return out


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("command", choices=("check", "compare"))
    a = p.parse_args()
    data = yaml.safe_load(FILE.read_text(encoding="utf-8"))
    problems = check(data)
    if a.command == "compare" and not problems:
        problems = compare(data)
    for x in problems:
        print(f"elements.yaml: {x}", file=sys.stderr)
    if problems:
        return 1
    print(f"elements.yaml: {len(data)} elements" + (", the same as in the sources" if a.command == "compare" else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
