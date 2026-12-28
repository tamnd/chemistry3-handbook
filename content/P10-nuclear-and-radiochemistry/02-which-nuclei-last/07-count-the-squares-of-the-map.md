---
title: Count the Squares of the Map
---

**Not yet tested by a person.** We planned this lab on paper and with a program, and no class has done it. It uses a table and no substance.

::: lab lab:nls-count-the-squares (Count the squares) {kind=data data=P10/ground-states materials=none}

*The question.* Do even numbers make nuclides last? You count, and then you test the rule on nuclides that were picked by chance.

*Before you start.* Of 74 stable nuclides in the table below, how many have an even number of protons *and* an even number of neutrons? Write down a guess: ______. And of ten rules of thumb that you test on ten cases, how many hits do you expect if the rule is right two times out of three? ______.

*First part: count.* These are all stable nuclides of the elements 40 to 60, by their mass numbers [@iaealivechart2026].

| Protons | Element | Mass numbers of the stable nuclides |
| ---: | :--- | :--- |
| 40 | zirconium | 90, 91, 92, 94 |
| 41 | niobium | 93 |
| 42 | molybdenum | 92, 94, 95, 96, 97, 98 |
| 43 | technetium | none |
| 44 | ruthenium | 96, 98, 99, 100, 101, 102, 104 |
| 45 | rhodium | 103 |
| 46 | palladium | 102, 104, 105, 106, 108, 110 |
| 47 | silver | 107, 109 |
| 48 | cadmium | 106, 108, 110, 111, 112, 114 |
| 49 | indium | 113 |
| 50 | tin | 112, 114, 115, 116, 117, 118, 119, 120, 122, 124 |
| 51 | antimony | 121, 123 |
| 52 | tellurium | 120, 122, 124, 125, 126 |
| 53 | iodine | 127 |
| 54 | xenon | 126, 128, 129, 130, 131, 132 |
| 55 | caesium | 133 |
| 56 | barium | 130, 134, 135, 136, 137, 138 |
| 57 | lanthanum | 139 |
| 58 | cerium | 136, 140 |
| 59 | praseodymium | 141 |
| 60 | neodymium | 142, 143, 145, 146, 148 |

: Stable nuclides of 21 elements, after the table of the data service. Another list can differ in a few places.

1. Mark each nuclide with an *odd* number of neutrons. Subtract the protons from the mass number.
2. Fill in four counts: even and even, even protons with odd neutrons, odd protons with even neutrons, odd and odd.
3. Find the longest row and the empty row.
4. Search the table for two nuclides with one *odd* mass number.

*Second part: test the rule.* A program picked ten threes of neighbours from the 1154 of @sec:nls-rule-tested, with a fixed starting number for its chance. The middle one has an odd number of neutrons. The numbers are $\log_{10}$ of the half-life in seconds.

| Middle nuclide | one neutron fewer | middle | one neutron more |
| :--- | ---: | ---: | ---: |
| germanium-61 | −6.96 | −1.36 | −0.89 |
| bromine-90 | 0.64 | 0.28 | −0.27 |
| antimony-112 | 1.88 | 1.73 | 2.60 |
| terbium-142 | 0.54 | −0.22 | 1.08 |
| thallium-182 | 0.51 | 0.49 | 0.84 |
| actinium-224 | 2.10 | 4.00 | 5.93 |
| protactinium-218 | −2.42 | −3.96 | −7.27 |
| uranium-235 | 12.89 | 16.35 | 14.87 |
| nobelium-255 | 1.71 | 2.32 | 0.46 |
| seaborgium-265 | −1.43 | 1.16 | −0.47 |

: Ten threes picked by chance.

5. For each line take the mean of the two outer numbers.
6. Write "hit" if the middle number is *smaller* than this mean. Count the hits.

*Questions.*

- *(a)* Which share of the 74 is even and even? Compare with the whole map, 140 of 244.
- *(b)* How many hits have you? Does this agree with 68 percent?
- *(c)* Which line fails by the most powers of ten?
- *(d)* Somebody sees your ten lines and says: "The rule is wrong." What do you answer?

*What we found with a program.* The counts are 46, 17, 11 and 0. The longest row is tin with ten, and the empty one is technetium. No two nuclides share an odd mass number. *(a)* 62 percent, and 57 percent on the whole map. *(b)* Four hits: antimony, terbium, thallium and actinium, the last one by a hair. Seven were expected. *(c)* Germanium-61 and uranium-235, both by about 2.5. *(d)* Ten cases are too few. If the rule is right in 68 of 100 cases, about one set of ten in fifteen has four hits or fewer. We had such a set, and we did not pick another one until it looked better. The 1154 cases together say what the ten cannot.

*What it does not show.* The three neighbours in a line can go different ways, by alpha or by beta. The rule mixes them all. And a table of half-lives leaves out all nuclides that nobody has made yet.
:::
