# Citation

Wikidata, the records of four elements: sodium (Q658, revision 2583338452), oxygen (Q629, 2582174240), hydrogen (Q556, 2582216528) and lead (Q708, 2582174843), read on 2026-12-23. The book reference is `wikidataelements2026`. The page of a record is `https://www.wikidata.org/wiki/` with the number of the record at the end.

Wiktionary, the English edition, the entries of the words in `groups.csv`, read on 2026-12-23. The book reference is `wiktionaryelements2026`.

## Files

`extract/names.csv` has every name of the four elements that the records hold, 903 rows.

| Column | What it holds |
| --- | --- |
| `element` | the element, in English |
| `code` | the code of the language in Wikidata |
| `language` | the name of the language, in English |
| `name` | the word |

`extract/groups.csv` has the words for oxygen and hydrogen that we looked up, 58 rows.

| Column | What it holds |
| --- | --- |
| `element`, `code`, `language`, `name` | as above |
| `group` | acid, water, fire, life, light in weight or borrowed. The sorting is ours |
| `says` | what the parts of the word mean, after the entry in Wiktionary |

## How it was made

A program copied the labels from the records. `fetch.py` compares them with the records again. It also sorts the names of sodium by their beginning: into the family of *natrium*, into the family of *soda*, and into the Chinese character that is read as *nà*. The rule for each script stands in the program.

## Uncertainty

- Volunteers write the records. A word can be wrong, or it can be a word that nobody uses. No speaker of these languages has read the table.
- A row is a code and not a language. English has three rows, and Chinese in its many forms has more than ten. So a count of rows is not a count of languages.
- Many languages of the world have no row at all.
- The entries in Wiktionary often give the source of a word without a reference.
