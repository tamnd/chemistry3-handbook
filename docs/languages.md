# Languages

This file gives how Chemistry 3.0 is written in English and Vietnamese. English is the source text. The Vietnamese text of a chapter follows its English text in a pull request of its own (D19). The system is that of Math 3.0 and Physics 3.0. What is special in chemistry is the names of elements and compounds (section 5). The reasons are in [plan/47-languages.md](plan/47-languages.md).

## 1. Principles

- **English is the source of truth.** Each change starts in English. A translation never adds, removes or reorders content. An error found by a translator becomes a fix of the English text.
- **Structure is shared, prose is translated.** Labels, numbers, math, formulas, units, figures, citations, problem levels, the concept graph and the Lean ties are the same in both languages.
- **The Vietnamese text is written for a Vietnamese reader,** not word for word. An example can change its setting, but not its numbers, its substances or its idea.
- **A translation is never silently out of date.** Each translated file records the English file and its hash. The toolchain knows which files are current, stale or missing.
- **One term for each concept.** The glossary fixes one Vietnamese term for each chemistry term (section 4).
- **Each language has its own style guide** in the spirit of [writing.md](writing.md): short sentences, one term for each concept, no filler.

## 2. Languages and their tags

| Tag | Folder | Name shown | State | Terms follow |
| --- | --- | --- | --- | --- |
| `en` | `content/` | English | source | the recommendations of IUPAC and ISO 80000 |
| `vi` | `i18n/vi/` | Tiếng Việt | active | the school programme of 2018 (GDPT 2018) and its textbooks, the standard Vietnamese university textbooks of chemistry, and TCVN |

`i18n/languages.yaml` holds the tags, the folders, the fonts and the reviewer of each language. It comes with the first translated chapter. Tags follow BCP 47. A new language needs a glossary, a person who knows chemistry in that language, and the decision of the author. None is planned before v2.0.0.

## 3. The order of work

1. **Write the chapter in English** in `content/<volume>/<chapter>/`.
2. **When the English text of the chapter is complete and read, write the Vietnamese text** in `i18n/vi/<volume>/<chapter>/`, with the same file names.
3. **Name the English file** in the front matter field `source` and its hash in `source_hash`. Fill `translator`, and leave `reviewed_by` empty until a review.
4. **Run `chb check --lang vi`.** It fails when the two texts differ in blocks, labels, equations, figures or problems, or in their order.
5. **A fix of the meaning changes both texts** in the same pull request. A fix of style only may leave the Vietnamese text one release behind, with a warning.
6. **A volume whose Vietnamese text is not complete goes out in English,** and the release notes say so. It does not stop the release.

The research volumes have a full Vietnamese text too. A person who teaches or works in chemistry in Vietnamese reads each volume before its first minor release. Until such a reader is found, the release notes say that the Vietnamese text has had no such reading.

### Front matter of a translated file

```markdown
---
title: Nhanh đến mức nào?
source: content/P2-general-chemistry-reactions-and-energy/06-how-fast/index.md
source_hash: 9c1f4e2a
translator: agent:vi-2027-01
reviewed_by: ""
---
```

## 4. The glossary

`i18n/vi/glossary.yaml` fixes one Vietnamese term for each chemistry term, so that a term has the same name in every volume. This is the file that `chb` reads today. [plan/47-languages.md](plan/47-languages.md) plans one file for each shelf, `i18n/glossary/<shelf>.yaml`; until `chb` reads that form, use the one file. Each entry has:

| Field | Example |
| --- | --- |
| `en` | rate of reaction |
| `vi` | tốc độ phản ứng |
| `home` | P2, the volume that defines it |
| `source` | the textbook or standard that the Vietnamese term follows |
| `note` | other terms in use, and why this one was chosen (optional) |
| `kept` | true when the English word is kept (optional) |

- **The concept registry uses the glossary.** The `term.vi` of a concept in `concepts/<shelf>.yaml` is its glossary term.
- **The sources, in this order:**
  1. the school programme of 2018 and its chemistry textbooks, for school terms;
  2. the standard Vietnamese university textbooks of chemistry, for university terms;
  3. the Vietnamese standards (TCVN), for the names of units and for hazard statements.
- **TCVN 5529:2010 and TCVN 5530:2010,** to which the programme refers, are read before the glossary is fixed.
- **A term that is not sure stays out** of the glossary until a source fixes it.
- **A research term with no Vietnamese word in use** keeps the English word in italics, with a short Vietnamese explanation at first use. The glossary marks it `kept: true`.
- **A term of mathematics or physics** (derivative, energy, wave function) comes from the glossary of the sister project.
- **Fix the terms of a volume before its Vietnamese text starts,** in one pull request that the reviewer of the language approves.
- **Translators use the glossary** and do not choose their own terms.
- **The names of the quantities.** The table of the quantities in the back matter (`::: quantities`, [content-format.md](content-format.md) section 6) takes the Vietnamese name of a quantity from `i18n/vi/quantities.yaml`, a map from the English name in `quantities/` to the Vietnamese name, else from the glossary. A name in neither stays in English in italics.

These terms need care from the first day, because everyday Vietnamese or an older book uses them in another sense:

| English | Vietnamese |
| --- | --- |
| substance | chất |
| compound | hợp chất |
| mixture | hỗn hợp |
| amount of substance | lượng chất |
| molar mass | khối lượng mol |
| concentration | nồng độ |
| activity | hoạt độ |
| equilibrium | cân bằng |
| rate of reaction | tốc độ phản ứng |
| solubility | độ tan |
| reducing agent | chất khử |
| oxidizing agent | chất oxi hoá |
| slope, of a line and of a curve at a point | độ dốc (school mathematics and Math 3.0 also write hệ số góc; this handbook has one word for both) |

## 5. The names of elements and compounds

Two styles live side by side in Vietnam. Older books, the pharmacy and the market write `natri clorua` and `axit axetic`. The school programme of 2018 uses the English names of IUPAC, `sodium chloride` and `acetic acid`, and keeps thirteen names of elements in Vietnamese. A child learns the new names, and the parents know the old ones. So the text uses the new name and gives the old one once.

**The thirteen names that stay Vietnamese:** vàng (gold), bạc (silver), đồng (copper), chì (lead), sắt (iron), nhôm (aluminium), kẽm (zinc), lưu huỳnh (sulfur), thiếc (tin), nitơ (nitrogen), natri (sodium), kali (potassium) and thuỷ ngân (mercury).

| Rule | Example |
| --- | --- |
| The text uses the names of the school programme of 2018 | sodium chloride |
| An element of the list keeps its Vietnamese name, with the English one at first use in each volume | natri (sodium), kali (potassium), sắt (iron) |
| Every other element has its English name, with the older one at first use | magnesium (magie), oxygen (oxi) |
| A compound has its IUPAC name, with the older one at first use, also when its element is on the list | sodium chloride (natri clorua), iron(III) oxide (sắt(III) oxit) |
| A volume for adults repeats the older name where a label in the market or the pharmacy uses it | acetic acid (axit axetic, in vinegar) |
| Formulas and symbols are the same in both languages | NaCl |
| The spelling follows the programme | hoá học, thuỷ ngân |

Iodine shows the rules at work, because its names differ most between the shop and the school:

| English | Vietnamese in the text | Older name, once at first use |
| --- | --- | --- |
| iodine, the element and the molecule $\mathrm{I_2}$ | iodine | iot, iốt |
| iodide, the ion $\mathrm{I^-}$ | iodide, ion iodide | iotua |
| sodium iodide | sodium iodide | natri iotua |
| iodine tincture, in the pharmacy | cồn iodine | cồn i-ốt |

So iodine is never short for iodide: in the iodine clock both are in the glass, and iodide alone does not make starch blue.

The element is natri and its salt is sodium chloride. Where the textbooks differ from the programme, the glossary says which one the books follow.

The registries hold the names. An element in `elements.yaml` has the fields `name_en`, `name_vi_element`, `name_vi_compound` and `name_vi_old`. A substance in `substances/` has `vi` and `vi_old` in its `names` ([content-format.md](content-format.md), section 2). Take the name from there. Until `\sub{}` works (v0.2.0), write both names by hand in the text, as the record has them.

## 6. What is shared and what is translated

| Part | Shared | Translated |
| --- | --- | --- |
| Labels, numbers, cross references | yes | |
| Math, formulas, symbols and units | yes | words inside `\text{}` go through the strings |
| Block structure (kinds, labels, attributes, order) | yes, checked | |
| Prose, titles, captions, goals, summaries | | yes |
| Names of substances | the formula | the name, by section 5 |
| Problems and solutions | levels, kinds and labels | text |
| Labs | the kit, the method and the numbers | the text, with the safety box first |
| Figures | the program and the data | the labels, through the sidecar file |
| Citations | keys and records | the print style follows the language |
| Lean boxes | the Lean statement | the words around it |
| Data files, code, comments in code | in English only | |
| Fixed words of the toolchain | | the strings of the language |

## 7. Rules for both languages

1. **Symbols, formulas and equations are the same** in both languages.
2. **Units use the SI symbols** in both languages.
3. **The decimal mark follows the language:** a point in English, a comma in Vietnamese (0,10 mol/L). `chb` sets it from `\qty{}` and `\const{}`. Never type it there. The sign inside a large number follows it too: English writes a comma from 10,000 on ("14,400"), Vietnamese writes a narrow space ("14 400"), and both write four digits without a sign ("1997"). Long constants have groups of three digits with a narrow space in both languages (299 792 458 m/s). [writing.md](writing.md), section 5, has the whole rule.
4. **Names of people keep their own spelling.**
5. **Translate the safety boxes first and read them twice.** A mistake there can hurt someone.
6. **Hazard statements use the official text of the GHS** in each language, never a new translation.
7. **No idioms and no word play in English,** so that the Vietnamese text can say the same thing.
8. **Look at each figure in both languages.** Vietnamese words are longer, and a label that fits in English can cover a bond in Vietnamese.
9. **All text is in Unicode NFC.** The check fails on text that is not NFC (I005).

## 8. States and outputs

| State | Meaning |
| --- | --- |
| missing | no translated file |
| draft | a file exists, and `reviewed_by` is empty |
| current | reviewed, and `source_hash` is the hash of the English file now |
| stale | reviewed, but the English file has changed since |

- **`chb i18n status`** prints the states of each volume; with `--files` it lists the files. To see what changed in an English file, use `git log -p` on that file.
- **`chb build --volume P2 --lang vi`** writes the Vietnamese PDF and EPUB. A release takes the Vietnamese books of a volume only when all its files are translated.
- **The website** has English at its root and Vietnamese under `/vi/`, with the same paths and anchors ([releasing.md](releasing.md)).
