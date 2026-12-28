---
title: Pairs and Round Numbers
---

Tin has ten stable isotopes. Its neighbour indium has one, and its neighbour antimony has two. Technetium, number 43, has none at all, although it stands in the middle of the metals. *What does tin have that its neighbours have not?*

## Even with even {#sec:nls-pairs}

Sort the 244 stable nuclides by one question: is the number even or odd?

::: figure fig:nls-even-odd {fig=p10-02-even-and-odd width=1}
The 244 stable nuclides, sorted by even and odd numbers of protons and neutrons [@iaealivechart2026].
:::

If even and odd did not matter, each of the four groups would hold about a quarter, 61. But 140 nuclides have both numbers even, and only 4 have both odd. The four are hydrogen-2, lithium-6, boron-10 and nitrogen-14, all at the beginning of the map.

So there is a gain in being two. Two particles of one kind share a level with opposite spins, and the strong force holds such a pair more tightly than two particles that sit apart. You can weigh this gain. Take one neutron out of tin, and ask what it costs.

| Tin | Neutrons | Price of one neutron, MeV |
| :--- | ---: | ---: |
| tin-116 | 66 | 9.56 |
| tin-117 | 67 | 6.94 |
| tin-118 | 68 | 9.33 |
| tin-119 | 69 | 6.48 |
| tin-120 | 70 | 9.10 |
| tin-121 | 71 | 6.17 |
| tin-122 | 72 | 8.81 |

The price goes up and down like a saw. A neutron with a partner costs nearly 3 MeV more than a single one. The slow fall under the saw is the slope of the valley: each further neutron sits higher.

*The rule of pairs.* **An even number of protons and an even number of neutrons make a nucleus lie low.** One odd number costs something, and two odd numbers cost twice.

## Two parabolas for one mass number {#sec:nls-two-parabolas}

Take an *odd* mass number. Then one of the two counts is odd, always one. All isobars are alike in this point, and they lie on one parabola with one bottom. That was mass number 99.

Take an *even* mass number. Now the isobars alternate: both numbers even, both odd, both even. The odd ones pay more, and so there are two parabolas, one above the other. A step of beta decay leads from one to the other.

::: figure fig:nls-two-parabolas {fig=p10-02-two-parabolas-of-64 width=1}
Isobars with mass number 64 [@wang2021b]. Copper-64 has 29 protons and 35 neutrons, both odd. It lies on the upper curve and has a lower neighbour on each side.
:::

In @fig:nls-two-parabolas nickel-64 and zinc-64 both lie at the lower curve. Zinc lies 1.10 MeV above nickel. But the way from one to the other leads over copper, and copper lies higher than both. So both are stable. In the table there are 41 even mass numbers with two stable nuclides each. No mass number has three.

Copper-64 itself can go to both sides, like potassium-40. The five nuclides of @sec:nls-parabola that go away from the bottom are of this kind.

## Why technetium has no place {#sec:nls-technetium}

Now the riddle of number 43. It is odd. So a stable technetium would need an even number of neutrons, or else both numbers are odd. Go through the mass numbers near the band.

- *Odd mass numbers.* Each has one bottom only, and it is taken: 95 and 97 by molybdenum, 99 and 101 by ruthenium.
- *Even mass numbers.* Technetium would have two odd numbers. Its neighbours molybdenum and ruthenium, with even numbers, lie lower: 94, 96, 98, 100, 102.

Every seat is taken by a neighbour. The same thing happens a second time, at number 61, promethium. No other element before bismuth is without a stable nuclide.

::: figure fig:nls-tin {fig=p10-02-ten-kinds-of-tin width=1}
Number of stable isotopes for each element [@iaealivechart2026]. Dark: an even number of protons. Light: an odd number. The two gaps are technetium and promethium, and tin is the longest bar.
:::

Look at the light bars. No element with an odd number has more than two stable isotopes: 26 have one, and 13 have two. Among the elements with even numbers only beryllium has as few as one.

## Round numbers {#sec:nls-magic}

And why has *tin* so many? Its number is 50. Look at the columns of the map too: 50 neutrons are found in five stable nuclides, and 82 neutrons in six. Next to them, 49, 51, 81 and 83 neutrons are found in one each.

Take one neutron after the other out of lead.

| Lead | Neutrons | Price of one neutron, MeV |
| :--- | ---: | ---: |
| lead-206 | 124 | 8.09 |
| lead-207 | 125 | 6.74 |
| lead-208 | 126 | 7.37 |
| lead-209 | 127 | 3.94 |
| lead-210 | 128 | 5.19 |

After 126 the price falls from 7.4 to 3.9 MeV. This is more than the saw of the pairs. It looks like the ionization energy after a noble gas, and the reason is alike: a shell is full, and the next particle must take a seat much higher up.

<!-- chb:allow W002 the name of the concept -->
::: definition def:nls-magic-number (Magic number) {lean="none: a definition"}
<!-- chb:allow W002 the name of the concept, and a count -->
A **magic number** is a number of protons or of neutrons with which a shell of the nucleus is full. The known ones are 2, 8, 20, 28, 50 and 82, and for neutrons also 126.
:::

An encyclopedia says that the word came from Eugene Wigner. Maria Goeppert Mayer explained them with shells in the years around 1949 and developed the model with Hans Jensen. All three shared the Nobel Prize in Physics of 1963 [@wikipediamagicnumber2026]. The numbers differ from those of the electron shells, for the force and the well are different.

Some nuclides have two round numbers: helium-4 (2 and 2), oxygen-16 (8 and 8), calcium-40 (20 and 20), calcium-48 (20 and 28) and lead-208 (82 and 126). Helium is the peak of the curve, and lead is the last black square. Polonium-210 has 126 neutrons too. Twelve other nuclides of polonium with an even number of neutrons throw out helium as their first way. A straight line through these twelve (the logarithm of the half-life against the energy) gives polonium-210 a half-life of about four days. It has 138 days.

## How good is the rule of pairs? {#sec:nls-rule-tested}

"Even lasts longer than odd" sounds safe. Test it. Take three neighbours in one row of the map, with the neutron numbers $N-1$, $N$ and $N+1$, where $N$ is odd. Does the one in the middle have a shorter half-life than the mean of its two neighbours? The mean is taken for the logarithms.

::: example ex:nls-rule-of-pairs (A rule with exceptions)
*The count.* The table has 1154 such threes with three measured half-lives. In 781 of them the odd one in the middle lives shorter. That is 68 percent.

*What a coin would give.* If even and odd did not matter, it would be about 50 percent, 577. Such a count would wander by about 17 from there. So 781 is no accident.

*Look back.* The rule is right two times out of three. It is a good guess and a bad proof. The half-life also depends on the size of the step, on the shells and on how much the nucleus must be rebuilt. Potassium-40, with two odd numbers, lives a billion years.
:::

How should you guess, then? In this order:

1. *How far from the band?* The nearer one mostly lasts longer. This counts most.
2. *Too heavy?* Above lead nothing lasts, and a smaller $Q$ of an alpha means a longer time.
3. *Pairs.* If two nuclides stand equally far, take the one with even numbers.
4. *Round numbers.* They help at 20, 28, 50, 82 and 126.

And then look into the table, for nobody can compute a half-life well from such rules.

::: check chk:nls-pairs
1. Which group does each belong to: neon-22, chlorine-35, nitrogen-14, iron-57?
2. Fluorine has one stable isotope. Is this a surprise? What do you expect for neon?
3. A row of the map holds tellurium-130, iodine-130 and xenon-130, all with mass number 130. Which one is the least likely to last?
4. Which costs more: a neutron out of calcium-48 or one out of calcium-49? Give the reason in one sentence.
:::

*A look back.* Pairs lie low, and full shells lie low. For an odd mass number one nuclide lasts, for an even one there can be two. Elements with even numbers have many stable isotopes, elements with odd numbers one or two, and two elements have none. These are good rules for a guess. Now you can count for yourself.
