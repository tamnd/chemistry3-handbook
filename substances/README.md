# Substances

This folder holds one record for each substance, in one file for each first letter of the id: `substances/a.yaml` has `acetic-acid`, `ammonia` and `ascorbic-acid`. The text, the figures and the site read the name, the formula and the structure from the record, so a typing error has one place to hide. The elements as atoms are in `elements.yaml`; a pure element that you can hold, as copper or iodine, is a substance and has its record here.

A file is a list of records in the order of their ids:

```yaml
- id: ascorbic-acid
  names:
    en: ascorbic acid
    iupac: "(5R)-5-[(1S)-1,2-dihydroxyethyl]-3,4-dihydroxyfuran-2(5H)-one"
    common: [vitamin C]
    vi: ascorbic acid
    vi_old: [axit ascorbic]
  formula: C6H8O6
  kind: molecular
  smiles: "C([C@@H]([C@@H]1C(=C(C(=O)O1)O)O)O)O"
  inchikey: CIWBSHSKHKDKBQ-JLAZNSOCSA-N
  cas: 50-81-7
  molar_mass: computed
  state: solid
  ghs: {clp: none, looked: 2026-12-22}
  kit: pharmacy
  home: P2
  sources: [pubchem:54670067, chebi:29073, wikidata:Q199678]
```

| Field | Meaning |
| --- | --- |
| `id` | small letters, digits and hyphens; unique in all files, and never changed after a release. An oxidation number is a part of it: `copper-ii-sulfate` |
| `names.en` | the name that the English text prints |
| `names.iupac` | a systematic name that IUPAC accepts. OPSIN reads it back to the structure |
| `names.common` | optional: other names in daily use |
| `names.vi` | the name that the Vietnamese text prints, by [docs/languages.md](../docs/languages.md), section 5 |
| `names.vi_old` | optional: the older Vietnamese names, for the first use in a text. Each one is found in a source, not made by a rule |
| `formula` | the formula as the text prints it, in the form of `\ce{}`: `CH3COOH`, `CuSO4.5H2O`, `SO4^2-` |
| `kind` | `molecular`, `ionic`, `ion`, `metal`, `network`, `coordination` or `polymer` |
| `smiles` | the structure. For the kinds `ionic`, `metal` and `network` it is only one formula unit, and not the arrangement in the solid. A polymer has none |
| `inchikey` | the key of the standard InChI of that structure |
| `cod` | the number of a crystal structure in the Crystallography Open Database. The kinds `metal`, `network` and `coordination` need it, because the InChI does not tell diamond from graphite |
| `cas` | the CAS number |
| `molar_mass` | `computed`: `chb` computes it from the formula and `elements.yaml`. `varies` for a polymer |
| `state` | `solid`, `liquid` or `gas` at 25 °C and 1 bar, or `aqueous` for a thing that the books use only in water |
| `ghs` | the harmonised classification, see below |
| `kit` | the kit that has it for a home lab, or `none`. The amounts and the concentrations are in `style/materials.yaml` |
| `restricted` | `true` for a substance on the list of the hazard policy. Then `kit` is `none` |
| `home` | the volume that uses it first |
| `sources` | the public records of the same substance: `pubchem:`, `chebi:`, `wikidata:` |
| `note` | optional |

The hazards come from Annex VI of the CLP Regulation (EC) No 1272/2008, in the consolidated text on EUR-Lex:

```yaml
  ghs: {clp: 053-001-00-3, signal: warning, pictograms: [GHS07, GHS09], statements: [H312, H332, H400], looked: 2026-12-22}
```

`clp` is the index number of the entry, and `looked` is the day when somebody read it. `clp: none` means that Annex VI has no entry for the substance. **It does not mean that the substance is harmless.** The makers classify such a substance themselves, and their safety data sheet says how. The entry is for the pure substance, or for the solution that the entry names, and not for the 3 percent solution of a pharmacy.

A record says what a substance is and which hazards it has. It never says how to make it or where to get it ([docs/plan/52-hazard-policy.md](../docs/plan/52-hazard-policy.md)).

The rules are in [docs/plan/44-numbers-and-data.md](../docs/plan/44-numbers-and-data.md). From v0.2.0, `chb check` reads the records, and `chb substances --verify` computes each structure again on a server.
