# References

This folder holds one YAML file for each work that the handbook cites, as `refs/kerr2019.yaml`. The first records are the main sources of P1 and P2, General Chemistry, from their blocks in [docs/plan/roadmap/P-physical.md](../docs/plan/roadmap/P-physical.md).

The key of a work is the family name of the first author in lower case ASCII and the year, as `kerr2019`. Add a letter after the year when one author has two works in one year (`moseley1913a`). The text cites a work with its key: `[@kerr2019]`, or `[@atkins2016, Chapter 7]` with a place ([docs/content-format.md](../docs/content-format.md)).

## Rules for sources

- **Write from understanding, not from one source.** A chapter uses at least three sources for its main content. One is a classic text and one is a recent text (2015 or later). One is of a different kind: a paper, a data set, lecture notes or a file of Mathlib or Physlib.
- **No copied text.** No sentence, derivation, figure or problem is copied from a source. An exercise taken from a source names it in its `source` attribute.
- **Primary sources for history and data.** A claim about who measured or found what, and when, cites the original paper or a reliable history. A data set cites its publisher and its version.
- **Recent results with care.** A result from 2020 or later is cited from its paper (journal, or arXiv with its identifier). If a result is not yet refereed, the notes say so.
- **Open sources first.** Where two sources are equal, the book cites the one that the reader can get for free.

## The record of a work

```yaml
key: atkins2016
type: book                      # book, article, chapter, inproceedings, thesis, report, standard, software, web
authors: [Peter Atkins, Loretta Jones, Leroy Laverman]
title: "Chemical Principles: The Quest for Insight"
edition: 7
publisher: W. H. Freeman
year: 2016
isbn: 978-1-4641-8395-9
open: false                     # true when the reader can get it for free
note: One sentence on what the reader gets from the work. Each chapter that cites it prints this.
uses:
  P1/08: The covalent radii.    # what one chapter takes from it; only that chapter prints it
```

| Type | Required fields |
| --- | --- |
| book | authors, title, publisher, year, and isbn or doi or url |
| article | authors, title, journal, volume, year, pages, and doi or url; a preprint gives its arXiv URL |
| chapter, inproceedings | authors, title, booktitle, publisher, year, pages |
| thesis | authors, title, school, year |
| report, standard | title, publisher, year, and number or url |
| software | title, version, url; Physlib and Mathlib also give the commit |
| web | title, url, accessed |

`note` is for every reader of the work, and it does not name a chapter. When several chapters take different things from a work, as from a data base, each one gets a line in `uses`: the volume and the chapter with two digits, and one sentence. `chb check` warns about a note such as "For P1, Chapter 8, the radii" (R006). A new line in `uses` is all that a chapter needs to change.

A data set is a `web` or `software` record with its version. Its licence goes in `note`, and its fetch script and checksums go in `data/<code>/`. The other allowed fields are `last_names`, `number`, `series`, `address`, `commit` and `open`; a field outside the list is a warning.

## Checks

`chb check` fails when a key in the text has no file here, and warns when a file here is not cited. `chb refs check` runs with network access on a server. A DOI must resolve and agree with the title and year in Crossref. An ISBN must have a valid check digit, an arXiv identifier must exist, and a URL must answer. The same work under two keys is a fault.

## Printing

A citation prints as "[Bain and Towns 2016]" or "[Perrin 1913, Chapter 4]"; three or more authors print as "[Kerr et al. 2019]". Each chapter ends with the works it cites, and each volume has a bibliography in the order of the keys.
