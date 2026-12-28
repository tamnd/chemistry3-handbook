---
title: How to read a record
---

A record of a crystal is a plain text file, and any editor opens it. This page goes through one of them from the top to the bottom. It is the record of rutile that Chapters 4 and 5 use: number 9004141 in the Crystallography Open Database [@cod9004141]. We leave out some lines and shorten others. The dots of such a file are always points, also on a computer in Vietnam that writes a comma.

## The head: who, where, when {#sec:m2-record-head}

| Line in the file | What it tells you |
| :------------------------------------ | :---------------------------------------- |
| `#$Revision: 291351 $` | the file has a history; if a number changes, you can find out when |
| `data_9004141` | here the data begin; one file can hold several blocks |
| `_publ_author_name` 'Meagher, E. P.', 'Lager, G. A.' | who measured |
| `_journal_name_full` 'The Canadian Mineralogist' | where it was printed |
| `_journal_volume` 17, `_journal_page_first` 77, `_journal_year` 1979 | the paper behind the file |
| `_publ_section_title` ... 'Sample at 25 degrees C' | the title, and here also the temperature |

Read the title first. This paper is about rutile that is *heated*, so the database has several records from it. If you take the wrong one, all your distances are those of a hot crystal, and nothing in the file will warn you a second time.

The head also says that the numbers came from another collection, and that you may use them if you name the paper. The name of the paper is the price, and you should always pay it.

## The box {#sec:m2-record-box}

| Line in the file | What it tells you |
| :------------------------------------ | :---------------------------------------- |
| `_chemical_formula_sum` 'O2 Ti' | the formula, with the letters in the order of the alphabet |
| `_space_group_IT_number` 136 | the number of the space group in the great tables, 1 to 230 |
| `_symmetry_space_group_name_H-M` 'P 42/m n m' | the symbol $P4_2/mnm$, typed without small letters |
| `_cell_length_a` 4.593, `_cell_length_b` 4.593, `_cell_length_c` 2.959 | the edges in ångström; times 100 they are in picometres |
| `_cell_angle_alpha` 90, and two more | the angles in degrees |
| `_cell_formula_units_Z` 2 | two units of TiO₂ in the box |
| `_cell_volume` 62.422 | the volume in cubic ångström |
| `_exptl_crystal_density_diffrn` 4.250 | the density in g/cm³, *computed* from the lines above |

In this part you can catch most of the wrong records, and it takes three small sums.

*The volume.* $4.593^2 \times 2.959 = 62.42$. It fits.

*The density.* Two units of 79.87 g/mol in this volume give 4.249 g/cm³. The file says 4.250. Probably an older molar mass is behind the last digit. A gap of 0.001 is nothing. A gap of a factor of two means that $Z_\mathrm{f}$ or the formula is wrong.

*The symbol and the edges.* The 4 in the symbol asks for $a = b$ and for three right angles (@sec:rpt-seven-systems). They are there.

A number in a bracket, as in `5.6401(2)`, is the uncertainty of the last digit. In this file there is none. So you do not know from the file how good 4.593 is, and for that you have to open the paper.

## The moves {#sec:m2-record-moves}

Sixteen lines follow, one for each move. Three of them are these.

| Line in the file | In words |
| :------------------------ | :---------------------------------------------------- |
| `x,y,z` | stay |
| `x,y,-z` | a mirror in the floor |
| `1/2-y,1/2+x,1/2+z` | a quarter turn, and half an edge up: the screw $4_2$ |

Take the third line and put in the place (0, 0, 0) of the first titanium. Out comes $(\tfrac12, \tfrac12, \tfrac12)$, the titanium in the middle. All sixteen lines give one of these two places. So titanium is there twice.

## The atoms {#sec:m2-record-atoms}

| Name | x | y | z | `_atom_site_U_iso_or_equiv` |
| :--- | --: | --: | --: | --: |
| Ti | 0.00000 | 0.00000 | 0.00000 | 0.00532 |
| O | 0.30510 | 0.30510 | 0.00000 | 0.00760 |

Two lines, and that is the whole crystal. The places are shares of the edges (@def:cub-fractional). The sixteen moves make four oxygens from the one: $(x, x, 0)$, $(-x, -x, 0)$, $(\tfrac12+x, \tfrac12-x, \tfrac12)$ and $(\tfrac12-x, \tfrac12+x, \tfrac12)$. Two titaniums and four oxygens are two units of TiO₂, as the box said. This is the best check of all, because it uses the moves, the places and the formula together.

The last number tells how much the atom swings or is smeared out, in square ångström. The root of 0.0053 is 0.073, so titanium is about 7 pm away from its place along any line. A value ten times as large, or a negative one, is a sign that somebody put the wrong atom there.

Some files have one more column, `_atom_site_occupancy`. It is 1 for a full place. If it is 0.5, only half of the cells have an atom there. For wüstite and for mixed crystals this column is the most important one (@lab:fex-weigh-the-model).

## What you get out of it {#sec:m2-record-out}

*How far is oxygen from the titanium in the corner? And from the one in the middle?*

To the corner: $0.3051 \times \sqrt 2 \times 459.3 = 198.2$ pm. There are two such oxygens.

To the middle: the oxygen at $(x, x, 0)$ is $(0.5 - 0.3051) \times \sqrt 2 \times 459.3 = 126.6$ pm away on the floor, and half of $c$, 147.95 pm, in height. So the distance is $\sqrt{126.6^2 + 147.95^2} = 194.7$ pm. There are four of these.

So the octahedron of rutile is a little long in one direction. You have found that in the evening at a kitchen table, with one text file and the root key.

## Seven questions for any record {#sec:m2-record-questions}

1. Is it the substance, the *form* and the temperature that you want?
2. Is it from a measurement, or did somebody compute the structure? Good files say so.
3. Do the volume and the density come out?
4. Do the moves and the places give the formula?
5. Is the shortest distance possible? Two atoms at 90 pm are a mistake, if neither of them is hydrogen.
6. Is an occupancy below 1, and does the paper say why?
7. What does the paper say that the file leaves out?

A record that fails one of these can still be useful. But then you know which of its numbers you must not trust.
