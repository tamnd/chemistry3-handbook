---
title: Summary
---

Eight lamps were green, and eight programs were wrong. @fig:tst-summary has the questions that make a green lamp worth something.

::: figure fig:tst-summary {fig=f5-02-summary-tests width=1}
Five questions before you trust a number. Each one is a kind of test.
:::

1. *A test is chosen by the mistake that it would show.* One for each rule, one at each edge, one bad input for each message (@alg:tst-choose). Water shows nothing, because nothing that can break touches it.
2. *Green is weak, and red is strong.* A green lamp speaks only for this input (@law:tst-green-is-weak). A hundred tests of one kind are one test.
3. *Ask if two numbers are near, not if they are equal.* Take the tolerance as a share of the wanted number. It must be wider than the rounding error and narrower than the smallest mistake that you want to see (@def:tst-near).
4. *When nobody knows the answer, you still know something about it.* Something stays the same, something changes in a known way, there is a limit where you know it, or a second way leads to it (@fig:tst-four).
5. *Test the tests.* Plant a mistake and look for the red lamp. A mistake that survives tells you which test is missing (@sec:tst-survivor).

These questions do not belong to programs only. A new method in the laboratory gets a sample whose content is known, and one without the substance. Somebody measures a sample twice, on two ways. These are the same tests, with glass.

## Formulas

| Formula | What it is good for | When it fails |
| ------------------------ | ------------------------ | ------------------------ |
| $\lvert\text{got} - \text{want}\rvert \le s \times \lvert\text{want}\rvert$ | to ask if a computed number is near the wanted one | when the wanted number is 0; then you need a size with a unit |
| error of a sum $\le n \times u \times S$, about | how much rounding a sum of $n$ positive numbers can collect | when some numbers have a minus sign and the sum gets small |
| $f(\text{before}) = f(\text{after})$ | to test a program without a table of answers | for a mistake that does not change $f$, such as two swapped names |

## Symbols

| Symbol | Meaning and unit | Where |
| ------------ | -------------------------------------- | ------------ |
| $s$ | tolerance, a share without a unit | @sec:tst-near |
| $u$ | the largest share that one rounding changes, $1.1 \times 10^{-16}$ for `float64` | @sec:tst-gaps |
| `==`, `!=` | is equal to; is not equal to | @sec:tst-equal |
| `t.Errorf` | turns the lamp red and prints the line | @sec:tst-what |
| `struct` | a box with parts that have names | @sec:tst-cases |

## Six questions for tomorrow

Close the book, and answer them a day from now. The section to go back to is in brackets.

1. Why does water find none of the eight mistakes? (@sec:tst-table)
2. What are the three kinds of input that every program needs as tests? (@sec:tst-choose)
3. Why is 0.1 plus 0.2 not 0.3 in the machine? (@sec:tst-equal)
4. From which two sides do you find a tolerance? (@sec:tst-which)
5. Which four questions help when there is no table of answers? (@sec:tst-four-questions)
6. All lamps are green. How do you find out if this means anything? (@sec:tst-plant)
