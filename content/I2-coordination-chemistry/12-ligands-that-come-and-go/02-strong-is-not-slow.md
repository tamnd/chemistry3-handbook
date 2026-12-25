---
title: Strong Is Not Slow
---

There is a word that has made more trouble in this field than any other: *stable*. Everyday language uses it for two things. A table is stable when it is hard to push over. A fashion is stable when it lasts.

## Put a mark on it {#sec:exg-mark}

How can one measure a change that changes nothing? In a glass with $\ce{[Ni(CN)4]^2-}$ and free cyanide, one cyanide leaves the nickel and another comes. (Free cyanide is a fast poison: sodium cyanide can kill if it is swallowed, breathed in or gets on the skin [@pubchem2026]. In the complexes it is a ligand. This page tells what was found, and nothing about how such a substance is handled.) Before and after there is the same complex, the same colour, the same needle. The glass looks dead.

The trick is a mark. Suppose that the free ligands of a solution have another isotope in them than the bound ones. For chemistry they are the same ligand, but a counter or a spectrometer can tell the two apart. After some time one looks how many marks have got into the complex.

::: figure fig:exg-mark {fig=i2-12-mark-one-cyanide width=1}
Four seats at each nickel, and free ligands. At the start only the free ones carry a mark (filled). At the end the marks are spread evenly over seats and glass. The number of filled seats at each metal was four all the time.
:::

Look at what has moved in the picture and what has not. No complex has fallen apart for good. No constant has changed: as many are bound as before. And yet all the ligands have changed their places. *At equilibrium* does not mean that nothing happens. It means that as much goes as comes (@def:far-equilibrium). The mark lets us see the going and the coming.

In 1950 Adamson, Welker and Volpe did this with marked cyanide and a row of complexes [@adamson1950]. The mark was radioactive, so this was the work of a licensed laboratory. We know the paper from its title and from the report of Begun, who collected all exchange measurements of those years [@begun1959].

::: figure fig:exg-strong-fast {fig=i2-12-strong-and-fast width=1}
What the measurements with marked cyanide found [@begun1959]. The number is $\log\beta$ for all the ligands of the complex, where the free table that we use has it [@phreeqcminteq2024].
:::

Nickel with four cyanide has $\log\beta_4 = 30.2$. Write this number out once: a one with thirty zeros. In a glass that holds a bit of free cyanide there is practically no free nickel. By every constant this is a strong complex. And the exchange was "immeasurably rapid". When they looked for the first time, it was over.

Fifty-two years later others could measure it, with carbon-13, which is not radioactive, and a magnet [@monlien2002]. Nickel, palladium and platinum all form the same flat square with four cyanides. Their speeds stand to each other as 200,000 to 7 to 1. The strong complex of nickel is among the fast ones.

Iron with six cyanides is the other case. $\log\beta_6$ is 35.4 for iron(II) and 43.6 for iron(III), and there the exchange was "negligible".

So here are two strong complexes with the same ligand. One is over before you look, and the other has not begun. The authors drew the lesson themselves: constants are "misleading in predicting exchange" [@begun1959].

## Two words {#sec:exg-two-words}

::: definition def:exg-labile-inert (Labile and inert) {lean="none: a definition, with nothing to prove"}
A complex is a **labile complex** if its ligands change so fast that the change looks complete as soon as the solutions are mixed. It is an **inert complex** if one can watch the change going on.
:::

The two words are Taube's, from 1952 [@taube1952]. In his Nobel lecture he said that he had set the border "arbitrarily" at the time it takes to mix [@taube1983]. He was right to say so. A complex with a half-life of ten milliseconds is labile for somebody with two beakers and inert for somebody with a fast instrument. Inert and labile are words for *times*, and between them there is no wall.

Stable, on the other hand, is a word for a constant. Keep the pairs apart.

| Question | Word | Measured as | What it compares |
| --- | --- | --- | --- |
| How much of it is there at the end? | stable, unstable | $\beta$, no time in it | two ends |
| How long until then? | inert, labile | $k$ or $\tau$, a time | an end and the top of the way |

::: law law:exg-two-axes (Two axes) {lean="none: a statement about measured numbers of two kinds, no theorem"}
How strongly a complex holds its ligands and how fast it exchanges them are two different facts. Neither of them can be read from the other. To describe a complex you need both numbers.
:::

::: figure fig:exg-two-axes {fig=i2-12-two-words-two-axes width=1}
Six complexes on a map. To the right is stronger, upwards is slower. An arrow means that the measurement gives only a border: faster than one could see, or no change found. The constants are sums over different numbers of ligands, so read the lower axis roughly.
:::

All four corners are taken. If strong meant slow, the points would lie on a line from bottom left to top right. They do not.

One point needs a word of its own. Cobalt with edta stands far up, although cobalt(II) changes a single water molecule in less than a microsecond. Here one ligand holds with six hands, and all of them have to let go before it can be exchanged. It was also measured in the cold, at 0 °C [@begun1959]. When this chapter later calls an ion fast or slow (@law:exg-inert-counts), it speaks of one single ligand with one hand, such as water.

::: misconception mis:exg-stable-means-slow (Stable means slow)
"This complex has a large constant, so its ligands stay on it for a long time."

You have @fig:exg-strong-fast in @sec:exg-mark against it. The picture behind the sentence is a valley: the deeper the valley, the harder to get out. For a ball that has to climb out all by itself this is right, and that is the true half. But the ligand that leaves is replaced by a new one, and the two pass each other *on the way*. The complex does not have to climb out of its valley. It has to get over the pass to a valley of the same depth, and the pass may be low.
:::

::: figure fig:exg-error-slow {fig=i2-12-error-stable-is-slow width=1}
Left, the wrong picture with one axis. Right, two valleys of the same depth, once with a low pass and once with a high one. The depth is the constant, the pass is the time.
:::

## Weak and slow {#sec:exg-weak-slow}

The other corner is just as important, because without it Werner would have had nothing to look at.

Take one chloride on two ions of the same charge. In water without other ions the constants are [@phreeqcminteq2024]

$$\ce{Fe^3+ + Cl- <=> [FeCl]^2+} \qquad \log K = 1.48$$

$$\ce{Cr^3+ + Cl- <=> [CrCl]^2+} \qquad \log K = 0.11$$

(The water that goes away is not written.) Iron holds the chloride 23 times better. And which one lets go first? Iron, and by far. Taube used this same pair in his lecture: chromium(III) has the smaller affinity for chloride, and it still loses it much more slowly [@taube1983].

<!-- chb:allow N007 computed here from the two constants -->

::: figure fig:exg-weak-slow {fig=i2-12-weak-and-slow width=1}
How long some complexes of cobalt(III) and chromium(III) take to lose half of one ligand. The scale is in powers of ten.
:::

| Complex | What goes | Half-life | At | From |
| --- | --- | --- | --- | --- |
| $\ce{[CoBr2(NH3)4]+}$ | a bromide, for water | about 5 minutes | not stated | [@wernermiolati1893] |
| $\ce{[Co(NH3)5(H2O)]^3+}$ | the water, for another water | 24.5 hours | 27 °C | [@begun1959] |
| $\ce{[Cr(H2O)6]^3+}$ | one water, for another | about 40 hours | 25 °C | [@begun1959] |
| $\ce{[Cr(NCS)(NH3)5]^2+}$ | the thiocyanate, for water | 74 days | 25 °C | [@begun1959] |
| $\ce{[Co(NCS)(NH3)5]^2+}$ | the thiocyanate, for water | 6.9 years | 25 °C | [@begun1959] |

<!-- chb:allow N007 the last two half-lives are computed here from the constants that the report prints -->

Another case is on the map: the green ion $\ce{[CrCl2(H2O)4]+}$. Its $\log\beta_2$ is −0.91. In thin water most of it should be gone. When the chloride outside was marked for 35 minutes, only a little of the mark had got in [@begun1959].

::: pitfall
Never write that a complex is "stable in water" because the solution looks the same after an hour. Perhaps it holds its ligands well. Perhaps it is only slow. The hour cannot tell you which.
:::

## Is there no link at all? {#sec:exg-link}

There is one, and it is honest to say so. For a step in which one ligand comes and goes, the constant is the quotient of two rates:

$$K = \frac{k_\text{in}}{k_\text{out}}$$

(@def:far-equilibrium). If two complexes take the ligand *in* equally fast, the one with the larger constant lets it *out* more slowly. Inside a family of similar ligands on one metal this often works. Between metals it fails, because $k_\text{in}$ itself differs by many powers of ten. The next section shows by how many.

::: check chk:exg-where-on-the-map
In @fig:exg-check-map four complexes A, B, C and D have no name.

1. Which one could Werner have studied with a filter and a needle, although it will not be there in the end?
2. Which one shows that "stable means slow" is wrong, and in which direction?
3. Somebody looks for a ligand that takes a metal ion out of a highly diluted solution *and* gives it to the next ligand quickly. Which corner?
4. For which of the four can you say, from its constant and nothing else, how long it stays?
:::

::: figure fig:exg-check-map {fig=i2-12-check-where-on-the-map width=1}
For @chk:exg-where-on-the-map. The points are made up.
:::

**Look back.** Two axes, four corners, and a word for each direction. When you hear "stable", ask: do you mean the constant or the clock?
