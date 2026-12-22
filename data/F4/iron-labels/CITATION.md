# Citation

Five labels of iron tablets, DailyMed, U.S. National Library of Medicine, read on 2026-12-23. The book references are `dailymed2021`, `dailymed2026`, `dailymed2026a`, `dailymed2015` and `dailymed2010`. The page of a label is `https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=` with the `setid` of the table at the end.

## File

`extract/labels.csv` has six rows of five labels. A and B come from one label, which gives two masses for the same iron.

| Column | What it holds |
| --- | --- |
| `salt_on_the_label` | the name of the salt, as the label has it |
| `salt_mg` | the mass of this salt in one tablet, in mg |
| `iron_mg` | the mass of iron in one tablet, in mg |
| `year` | the year of the label on DailyMed |
| `setid` | the number of the label on DailyMed |

This is a data set to analyse. Nobody needs a tablet for it. Too much iron is a poison, and most of all for small children.

## Two typings

A program took the numbers from the files of the five labels. `typed-again/` was typed from the words of the labels, and it was typed first. All numbers are the same. Both typings were made by programs, and no person has compared the table with the labels yet. `fetch.py` looks for the words again. A company can change its label; then the checksum changes, and the words decide.

## Uncertainty

- The labels give whole milligrams. So 65 mg can be anything from 64.5 to 65.5 mg.
- A label gives the mass that a tablet should have. It gives no error and no result of a measurement.
- Row F: the label has "Dried Ferrous Sulfate 325 mg" in one place, and "325 mg (Equivalent to 65 mg of elimental IRON)" in another. The two do not fit together, and both stay in the table.
