---
title: Summary
---

A text of seven characters goes in, and a list of atoms comes out. @fig:hlo-summary has the way from the one to the other.

::: figure fig:hlo-summary {fig=f5-01-summary-hello width=1}
From the label to the mass in one line, with the place in the chapter where each step is made.
:::

1. *A program is a recipe that is followed to the letter.* A value has a name and a kind. The compiler finds what breaks the rules of the language, and it does not find a wrong idea (@mis:hlo-it-runs).
2. *First cut, then count.* A capital begins a symbol, and a small letter goes on with it. Digits are read until they end. The place where a round ends is where most slips of one are made (@sec:hlo-slip).
3. *A bracket needs a pile.* Each opening bracket puts an empty list on top. Each closing bracket takes it off and adds it to the list below as many times as its number says (@alg:hlo-parse). The rules never say how high the pile may be.
4. *A wrong input gets a sentence.* The program says what it found, where, and what it expected, and it never mends in silence (@alg:hlo-error). What it does read may still be nonsense, because it knows no chemistry (@mis:hlo-it-knows).

You could take these four to any other text that a program must read: a table from an instrument, a structure in a file, the peaks of a spectrum. Cut it, keep a pile where things lie inside each other, and tell the person where it went wrong.

## Formulas

| Formula | What it is good for | When it fails |
| ------------------------ | ------------------------ | ------------------------ |
| $M = \sum_i n_i M_i$ | the molar mass from the counts $n_i$ of a list | an element without a standard atomic weight, such as technetium |
| $n\,(a + b) = n\,a + n\,b$ | the number behind a bracket, for masses and for counts | for properties that do not add up, such as volume and colour |
| $n \to 10\,n + d$ | a number from its digits $d$, one after the other | when the number is too long for its box |

## Symbols

| Symbol | Meaning and unit | Where |
| ------------ | -------------------------------------- | ------------ |
| $M$ | molar mass, g/mol | @sec:hlo-mass |
| $n_i$ | how many atoms of the element $i$ one unit has | @sec:hlo-mass |
| `int`, `float64` | whole number; number with decimals, about 16 digits | @sec:hlo-box |
| `string`, `rune` | a text; one character as a number | @sec:hlo-five-baskets |
| `error`, `nil` | what went wrong, as a value; nothing went wrong | @sec:hlo-error-value |

## Six questions for tomorrow

Close the book, and answer them a day from now. The section to go back to is in brackets.

1. The compiler is content. What do you still not know? (@sec:hlo-break-it)
2. How does a program tell `CO` from `Co`? (@sec:hlo-one-or-two)
3. Why is one list not enough for a formula with a bracket? (@sec:hlo-pile)
4. What does the 5 count in $\ce{CuSO4.5H2O}$, and up to where? (@sec:hlo-number-in-front)
5. When does a text have more bytes than characters? (@sec:hlo-bytes)
6. Which three things belong in a message about a mistake? (@sec:hlo-messages)
