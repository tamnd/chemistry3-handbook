# Numbers, substances and data

This file gives the rules for every number, every substance and every data set in Chemistry 3.0. A chemistry book has more of them than a physics book: thousands of substances, each with a name, a formula, a structure, a mass and a few properties, and each a place where a typing error can hide. The answer is records: a thing is written down once, with its source, and the text, the figures, the examples and the site read it from there.

## The registries

| Registry | One record holds | Source |
| --- | --- | --- |
| `constants/` | A constant of nature: symbol, value, uncertainty, unit, version | SI Brochure, CODATA |
| `quantities/` | A quantity: symbol, name, dimension, SI unit, home volume | IUPAC Green Book, ISO 80000 |
| `elements.yaml` | An element: number, symbol, English and Vietnamese name, standard atomic weight with its uncertainty or interval, electron configuration, radii, ionization energies, electronegativities with the name of each scale, discovery | IUPAC; NIST; papers named for each column |
| `substances/` | A substance: the fields of the next section | Names from ChEBI and Wikidata; PubChem only to compare |
| `reactions/` | A reaction that more than one chapter uses: equation, type, home | Computed values from the thermodynamic tables |
| `thermo/` | ΔfH°, ΔfG°, S°, Cp with state, temperature, uncertainty and source | One named table for each volume, listed in its front matter |
| `spectra/` | Peaks and curves of a compound with the instrument and the licence | The open spectral databases |

Each registry is a folder with small files, one for each shelf or each letter, so that two writers do not change the same file (D22).

## The record of a substance

```yaml
id: ascorbic-acid
names: {en: ascorbic acid, iupac: "(5R)-5-[(1S)-1,2-dihydroxyethyl]-3,4-dihydroxyfuran-2(5H)-one", common: [vitamin C], vi: ascorbic acid, vi_old: [axit ascorbic]}
formula: C6H8O6
kind: molecular
smiles: "C([C@@H]([C@@H]1C(=C(C(=O)O1)O)O)O)O"
inchikey: CIWBSHSKHKDKBQ-JLAZNSOCSA-N
cas: 50-81-7
molar_mass: computed          # chb computes it from the formula and the atomic weights
state: solid
ghs: {clp: none, looked: 2026-12-22}   # the entry in Annex VI of the CLP Regulation, with its statements and the date
kit: pharmacy                 # the kit that allows it at home, or none
home: P2
sources: [pubchem:54670067, chebi:29073, wikidata:Q199678]
```

substances/README.md has all fields.

`chb` checks each record:

1. The structure gives the formula, the InChIKey and the molar mass. The InChI is the standard one of the pinned release (1.07.5). A coordination compound or a solid has a second key, such as its number in the Crystallography Open Database, because the InChI for inorganic molecules is still a beta.
2. The systematic name gives the same structure when OPSIN can read it. OPSIN reads English names, so a person checks the Vietnamese one.
3. The formula and the InChIKey agree with the public record that `sources` names. A person looks at each difference.
4. The hazard statements have a source and a date. The source is the CLP Regulation (EC) No 1272/2008 in its consolidated text on EUR-Lex, which may be reused with credit. The inventory of ECHA may not be copied into a book that others may sell.
5. A substance on the list of the hazard policy (52-hazard-policy.md) has `kit: none` and the mark `restricted`, and then the text that uses it needs the safety review.

In the text, `\sub{ascorbic-acid}` prints the name, and links to the substance box and the 3D structure on the site.

## Constants and atomic weights

- Constants come from CODATA 2022, typed from the paper of the task group (CC BY), not copied from the site of NIST. Each entry names its version in the field `version`. The seven defining constants of the SI are exact.
- Atomic weights are the IUPAC standard atomic weights, table of 2024. Fourteen or so elements have an interval and not one value, because their isotopes vary in nature: carbon has [12.0096, 12.0116]. A record has the interval and the abridged value. The books teach this in P1 and use the abridged values in examples.
- The gas constant is 8.314 462 618 153 24 J/(mol K), an exact product of two defining constants, and is given to the digits that the level needs. No volume uses 0.082 L atm/(mol K) without its unit and its reason.
- Standard pressure is 1 bar. A table with 1 atm is converted, and the record says so.
- Temperature in an equation is in kelvin. Text and labs give degrees Celsius too.

## Units and digits

SI units, with the units that chemists use beside them: the litre and mol/L, the ångström in crystallography, the electronvolt for orbital energies, cm⁻¹ in spectroscopy, the dalton for the mass of a molecule, ppm with the meaning stated (by volume, by mass, or on the NMR scale). kJ/mol is the unit of energy; kcal/mol appears once in each volume where the literature uses it, with the factor.

| Level | Digits and uncertainty |
| --- | --- |
| elementary | Whole numbers, "about", more and less |
| middle | Decimal numbers, rounding, "how sure are we?" |
| high | Significant figures; the spread of repeated measurements |
| undergraduate and above | A value with its standard uncertainty, as 24.79(5) kJ/mol; the digits of a pH follow the uncertainty of the activity |

Worked examples keep full precision in the middle and round at the end. The build computes each example again from its inputs.

Uncertainty follows the *Guide to the Expression of Uncertainty in Measurement*. F3 is the home, and F8 has fits and experimental design.

## Computed numbers

A number from a quantum chemistry or simulation code is a number with a method. The text gives the method, the basis set, the code and its version, and the error of that method for that kind of number. "The calculation gives 74 kJ/mol; for reactions of this kind the method is wrong by about 8 kJ/mol" is a full sentence. The input files are in `calc/<code>/` with the output that the text uses.

## Data sets

Each data set has a folder `data/<code>/<name>/`:

| File | What it holds |
| --- | --- |
| `fetch.py` | The script that gets the data, with the address, the query and the date |
| `SHA256SUMS` | The checksum of each file |
| `LICENSE.md` | The licence, copied from the source, with the date it was read |
| `CITATION.md` | How to cite the data, and the papers that made them |
| `extract/` | The part that the lab uses, under 2 MB |
| `raw/` | In place of `extract/`, or beside it: files of the source byte for byte, when their faults are the lesson |

A table from an old paper is typed twice by two different hands and compared, and `CITATION.md` names the page. Facts are free to use, but the selection and form of a database can be protected, so the licence of the database is read first.

## The main sources and their terms

01-research-2026.md has the full table with links. The rule for each group:

| Group | Examples | Rule |
| --- | --- | --- |
| Open for any use, with credit | PDB, QM9, Wikidata (all CC0); the Crystallography Open Database (most files in the public domain; files from journals of the International Union of Crystallography have their own terms, so read the head of each file); ChEBI, OQMD, the AlphaFold Database (CC BY); US federal agencies such as NOAA, NASA, USGS | Extracts are kept in the repository. These are the default sets |
| Open, with conditions | PubChem (each depositor has terms), ChEMBL and the Open Reaction Database (share-alike), MassBank (by record) | The extract keeps the licence of the source, apart from the licence of the text. A record marked non-commercial is not used |
| Terms not confirmed | Materials Project, NMRShiftDB2, EMDB, the Active Thermochemical Tables | Linked and not copied, until a person has read the terms |
| Free to read, not to copy | NIST Standard Reference Data (the WebBook, JANAF, CCCBDB, the kinetics database, the constants site), SDBS, the CSD | Link, and give single values with a citation where the terms allow it. The free grant of NIST for its other data does not hold for these |
| Closed | Commercial handbooks and databases | Named as a place to look; nothing is copied |

When a licence is unclear, the data set is linked and not copied, and an issue asks the owner.

## Rules

1. No constant, atomic weight, molar mass or thermodynamic value is typed by hand in the text.
2. Each number has a unit or is marked as a pure number.
3. Each measured value names its source and year; each computed value its method.
4. A value that changes is changed in one place, and the release notes say so.
5. Two sources that disagree are both given when the difference matters to the reader. How chemists came to disagree is often the best story of the chapter.
6. Simulated readings are marked "simulated" in the text, the caption and the file.
