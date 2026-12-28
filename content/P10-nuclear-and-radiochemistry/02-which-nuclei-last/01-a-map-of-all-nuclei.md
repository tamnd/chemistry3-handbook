---
title: A Map of All Nuclei
---

The periodic table has one place for each element. That was enough as long as only the electrons mattered. But chlorine-35 and chlorine-37 share one place, and one of the three kinds of potassium in your body changes by itself while the other two do not. *Where can you see such differences at one glance?*

## Two numbers make a place {#sec:nls-two-numbers}

A nucleus is told by two counts, its protons and its neutrons. Give each count its own direction, and you have a map. In this volume the protons go upward and the neutrons go to the right. Some books turn it round, so look at the axes first.

::: definition def:nls-nuclide (Nuclide) {lean="none: a definition"}
A **nuclide** is a kind of atom with a certain number of protons, $Z$, and a certain number of neutrons, $N_\mathrm{n}$. Their sum is the mass number $M = Z + N_\mathrm{n}$. We write it as a word, *potassium-40*, or as a symbol, ⁴⁰K.
:::

Many books write $A$ for the mass number. In this volume a slanted $\mathcal{A}$ is the activity of a sample, and so we use $M$.

"Isotope" and "nuclide" are often mixed up. Isotopes are relatives: a nuclide is an isotope *of* something. Potassium-40 is a nuclide. It is an isotope of potassium. "Give me a list of all isotopes" is a sentence like "give me a list of all cousins".

::: figure fig:nls-relatives {fig=p10-02-isotopes-isobars width=1}
A piece of the map round potassium-40. Its isotopes lie in the same row. Its isobars, with the same mass number, lie on a slope from the upper left to the lower right. The small picture shows where the piece belongs.
:::

Three directions are worth a look in @fig:nls-relatives.

- In a *row* the number of protons is the same. These are the *isotopes* of one element.
- On a *slope* the sum is the same, here 40. Such nuclides are called *isobars*, from the Greek words for "equal weight". Step up one row, and you must go one square to the left to stay on the slope.
- In a *column* the number of neutrons is the same. These relatives have a name too, isotones, but we do not need it.

Keep the slope in mind. Most changes in this chapter go along it.

## What a square tells {#sec:nls-one-square}

Each square of the map is a small card, and @fig:nls-one-square shows how to read it. The colour says what the nuclide does.

::: figure fig:nls-one-square {fig=p10-02-one-square width=1}
Four squares, much enlarged: a nuclide that lasts, one that sends out beta rays, one that takes in an electron, and one that sends out alpha rays. Half-lives, ways and shares from the data service of the International Atomic Energy Agency [@iaealivechart2026], energies from the masses [@wang2021b].
:::

The *half-life* is the time in which half of a large number of such nuclei change. You know it from P2 (@def:fas-half-life) and from S13 (@sec:dec-no-age). It says nothing about a single nucleus. Chapter 3 makes a law out of it.

The colours are the same in the whole volume. Black lasts. Blue is beta, β⁻: a neutron becomes a proton. Violet is the opposite way, where a proton becomes a neutron. Yellow is alpha, α: a helium nucleus leaves. The letter always stands beside the colour.

::: figure fig:nls-chart {fig=p10-02-chart-of-nuclides width=1 interactive=chart-of-nuclides}
The whole map, coloured by the way in which each nuclide changes [@iaealivechart2026]. Of 3386 nuclides 1372 go the blue way, 1093 the violet one, and 479 throw out helium. For 44 the table names no way, and 154 do something rarer.
:::

Now you can read the map as a whole. Blue lies on the right of the black band, where neutrons are too many. Violet lies on its left, where protons are too many. Yellow lies mostly high up, among the heavy nuclei, with a few squares lower down, for example near 53 protons. No blue square lies far to the left, and no violet one far to the right. (The thin blue line that sticks out at 92 protons belongs to uranium. For these nuclides the table names a way, but no half-life and no year in which somebody found them.) Something tells apart the two sides, and in the next section we look for it.

## What "stable" means {#sec:nls-stable}

The table says *stable* of 244 nuclides. This word needs care. It does not say "for ever". It says that nobody has seen one of them change.

Bismuth-209 is a good story. For a long time it was the heaviest stable nuclide of the books. Its mass said that it could throw out helium, but nobody had seen it. In 2003 five people in France cooled a crystal with bismuth to 0.02 degrees above absolute zero and waited. They found the helium [@demarcillac2003]. The table of today gives a half-life of $2.01 \times 10^{19}$ years [@iaealivechart2026]. That is more than a billion times the age of the universe, and still it is not "never".

So the number 244 depends on the list. An encyclopedia counts 251 [@wikipediastablenuclide2026]. The two lists do not agree on which reports of a slow change are good enough, and the second one also counts a long-lived *excited* nucleus of tantalum. We keep to one table, that of the data service, and we count with a program.

::: example ex:nls-three-lists (How long is the list of the slow ones?)
*The question.* The table has 2963 nuclides with a measured half-life. In how many of them is it longer than a year? Guess first.

*The count.* It is 151. Another 475 have between an hour and a year. For 1446 the half-life is shorter than ten seconds.

*Look back.* Most of the coloured area on the map is a place that exists for a moment. The nuclides that you can meet in a rock, in a bone or in a hospital are few, and they lie close to the band. *Close to the band* and *slow* belong together, and @sec:nls-parabola will show why.
:::

::: check chk:nls-find-the-square
::: figure fig:nls-check-square {fig=p10-02-check-find-the-square width=1}
A piece of the map with four marked squares, A to D. The numbers on the axes are complete.
:::

1. Carbon-14 has 6 protons. Which letter marks it?
2. Which two letters are isobars, and which two are isotopes?
3. Square D changes on the blue way, so one neutron becomes a proton. Which nuclide is the daughter? Where does it lie?
4. Somebody says: "Oxygen-16 and nitrogen-15 are isobars, for they lie on neighbouring squares." What is wrong?
:::

*A look back.* The map has a place for each nuclide. Rows hold isotopes, and slopes hold isobars. The black band is thin, and each side of it has its own colour. Why is there a band at all?
