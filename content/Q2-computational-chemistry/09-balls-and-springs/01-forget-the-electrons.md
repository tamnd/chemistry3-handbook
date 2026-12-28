---
title: Forget the electrons
---

You want to know how a drop of liquid argon looks from inside. Ten thousand atoms are not many for a drop. It has a radius of about five nanometres. How long would a program need for *one* arrangement of these atoms, if it counts the electrons?

## The price of ten thousand atoms {#sec:spr-price}

We can measure the price for small molecules and look how it grows. We took straight chains of carbon atoms with their hydrogen atoms: methane, ethane, and so on. For each we asked three programs for one energy and its slopes, on one thread of an ordinary server (@fig:spr-price).

::: figure fig:spr-price {fig=q2-09-price-of-ten-thousand width=1}
The time for one energy with its slopes against the number of atoms, our own runs. Both axes go in powers of ten. Each line goes through the points and then on to 10,000 atoms. For GFN2-xTB and MMFF94 it uses only the molecules with 50 atoms or more. The dashed part of a line is a guess, because we did not run it.
:::

Take butane, with 14 atoms. The density functional B3LYP with the set def2-SVP needed about a minute. The quick method GFN2-xTB [@bannwarth2019], which Chapter 7 uses for its many shapes, needed less than a tenth of a second. The third program has no electrons. It is MMFF94, a sum of springs and pairs [@tosco2014], and it needed less than a ten-thousandth of a second.

The prices also grow in different ways. When the molecule gets twice as large, B3LYP needs about four times as long. The two quick programs are nearly as steep, once the molecule is large enough to give them work. So the way to 10,000 atoms is long. This is what the lines say:

| | butane, 14 atoms | 10,000 atoms, by the line |
| --- | ---: | ---: |
| B3LYP/def2-SVP | 57 s | about a year |
| GFN2-xTB | 0.06 s | some hours |
| MMFF94 | 0.00007 s | some seconds |

Table: The time for one energy with its slopes, and what the three lines make of it.

Do not take these numbers for more than they are. The server had other work, the programs could be set up better, and a line that goes on for a factor of 500 is a weak guide. But a factor of a million does not go away with a better set-up. And one arrangement is not enough. To follow the atoms for ten picoseconds you need about 10,000 arrangements, one after the other. The force field does it in a night. For the density functional it is out of the question.

## What is left when the electrons are gone {#sec:spr-survive}

What did the electrons do for us in Chapters 4 to 7? For each place of the nuclei they gave one number, the energy. And the energy had a slope, which pushed the nuclei. *The nuclei never asked where the number came from.* If somebody gives you a formula with nearly the same numbers, the nuclei do nearly the same.

::: definition def:spr-force-field (Force field) {concept=force-field lean="none: a name for a formula with a table"}
A **force field** is a formula that gives an energy for the places of the atoms, together with the table of the constants in it. It has no electrons. The constants are fitted to measured values or to calculations with electrons.
:::

The word has nothing to do with a field in space. It means that you get the force on each atom from it, as the slope of the energy.

So a force field can answer questions about places: which shape, which neighbours, how dense, how fast something wanders. It cannot answer a question about the electrons themselves, because they are not in the formula. @fig:spr-survive sorts some questions.

::: figure fig:spr-survive {fig=q2-09-questions-that-survive width=1}
Questions on both sides of the border. For those on the left, a formula for the energy of the places is enough. For those on the right, the electrons change their state or their partners.
:::

Look at the right side once more. Each time a bond is made or broken, or an electron moves to another place. *Whenever the electrons do something new, a fixed formula for the old state is of no use.*

::: remark rem:spr-enough (Enough is a weak word)
The left side of @fig:spr-survive says that a force field *may* answer. Whether its answer is good depends on its constants, and you must test it against something that was measured. Section 6 does this for argon.
:::

::: check chk:spr-electrons
@fig:spr-check-electrons has eight questions.

1. For which of them must somebody count electrons?
2. Take one of the others. What must the force field have been fitted to, so that you trust its answer?
:::

::: figure fig:spr-check-electrons {fig=q2-09-check-electrons-needed width=1}
Eight questions about molecules and liquids.
:::
