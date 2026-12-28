---
title: Grams, Becquerels, Atoms
---

Two bottles stand on a table. In one is a gram of a nuclide that needs billions of years for one half. In the other is a millionth of a gram of a nuclide that needs eight days. Which of the two makes the counter click faster?

## Three questions about one bottle {#sec:clk-three-questions}

People ask "how radioactive is it?", and they may mean three things. How many atoms are there? How often does one of them decay? How long does it go on? @fig:clk-three-questions keeps them apart.

::: figure fig:clk-three-questions {fig=p10-03-three-questions width=1}
Three questions, three quantities, three units. Any two of them give the third one, if the nuclide is known.
:::

The second question has its own quantity. Each of the $N$ atoms has the chance $\lambda$ for each second, so in one second $\lambda N$ of them go.

::: definition def:clk-activity (Activity of a sample) {lean="none: a definition, with nothing to prove"}
The **activity of a sample** is the number of its decays in a time, divided by this time, in the mean:
$$ \mathcal{A} = \lambda N. $$ {#eq:clk-activity}
Its unit is the becquerel. $\qty{1}{Bq}$ is one decay per second.
:::

Three things are left out of this number, and you should know them. It does not say *what* is sent out, an alpha particle or a gamma ray, or with which energy. It does not say how many of the decays a counter sees. That is a share, and Chapter 4 deals with it. And it does not say what the rays do to a body, which is the subject of Chapter 6. A becquerel is a count of events and nothing more.

Because $N$ falls by the law of decay, the activity falls by the same law with the same half-life:

$$ \mathcal{A} = \mathcal{A}_0\,\mathrm{e}^{-\lambda t}. $$ {#eq:clk-activity-falls}

That is why a clicking counter is as good as a look into the jar. It counts the decays, and the decays fall in step with the atoms.

## Few and fast, or many and slow {#sec:clk-few-or-many}

The same activity can come from a few atoms in a hurry or from a great many that take their time.

::: figure fig:clk-few-or-many {fig=p10-03-few-fast-or-many-slow width=1}
Two samples with the same activity, two decays in each hour. On the left are few atoms with a short half-life, on the right many with a long one. Tomorrow the two will no longer be equal. A model with chosen numbers.
:::

Turn @eq:clk-activity round and you see how many atoms stand behind one decay per second:

$$ N = \frac{\mathcal{A}}{\lambda} = \mathcal{A}\,\tau. $$ {#eq:clk-atoms-behind}

The number of atoms is the activity times the mean life. For 1 Bq of fluorine-18 that is 9,500 atoms. For 1 Bq of uranium-238 it is $2.0\times 10^{17}$.

## From grams to becquerels {#sec:clk-grams}

A balance gives grams. The law needs atoms. The bridge is the mole: mass over molar mass times $N_\mathrm{A}$. So the activity of the mass $m$ is

$$ \mathcal{A} = \frac{\ln 2}{t_{1/2}}\,\frac{m\,N_\mathrm{A}}{M}. $$ {#eq:clk-grams}

Here $M$ is the molar mass of the nuclide, as in P1. In Chapters 1, 2 and 10 of this volume $M$ is the mass number. Mixing them up does little harm here: for a heavy nuclide the molar mass in g/mol is the mass number, to better than one in a thousand.

::: example ex:clk-caesium-gram (One gram of caesium-137)
Caesium-137 has the half-life 30.08 years [@iaealivechart2026]. How many decays per second has one gram?
$$ \lambda = \frac{\qty{0.6931}{}}{\qty{30.08}{}\times \qty{365.25}{}\times \qty{86400}{s}} = \qty{7.30e-10}{}\ \mathrm{s}^{-1} $$
$$ N = \frac{\qty{1}{g}}{\qty{136.9}{g/mol}}\times \qty{6.022e23}{}\ \mathrm{mol}^{-1} = \qty{4.40e21}{} $$
$$ \mathcal{A} = \lambda N = \qty{3.2e12}{}\ \mathrm{Bq}. $$

*Check.* 1 Bq of it has $\tau = 1.37\times 10^{9}$ s and so $1.37\times 10^{9}$ atoms, in the mean one decay for each second of the mean life. A gram has $3.2\times 10^{12}$ times as many.

*What it means.* When a map gives thousands of becquerels of caesium for a square metre of soil, the mass behind it is about a billionth of a gram. No balance finds this, and a counter does it with ease.
:::

Here are the seventeen nuclides that this volume uses most.

| Nuclide | Half-life | What it does | Decays per second in 1 g | Atoms behind 1 Bq |
| :--- | ---: | :--- | ---: | ---: |
| carbon-14 | 5,700 years | beta | 1.7 × 10¹¹ | 2.6 × 10¹¹ |
| fluorine-18 | 109.77 min | positron, or capture of an electron | 3.5 × 10¹⁸ | 9.5 × 10³ |
| potassium-40 | 1.248 × 10⁹ years | beta, or capture of an electron | 2.7 × 10⁵ | 5.7 × 10¹⁶ |
| cobalt-60 | 1,925.3 days | beta, then two gammas | 4.2 × 10¹³ | 2.4 × 10⁸ |
| strontium-90 | 28.91 years | beta | 5.1 × 10¹² | 1.3 × 10⁹ |
| molybdenum-99 | 65.92 h | beta | 1.8 × 10¹⁶ | 3.4 × 10⁵ |
| technetium-99m | 6.007 h | gamma | 2.0 × 10¹⁷ | 3.1 × 10⁴ |
| technetium-99 | 2.111 × 10⁵ years | beta | 6.3 × 10⁸ | 9.6 × 10¹² |
| iodine-131 | 8.025 days | beta, then a gamma | 4.6 × 10¹⁵ | 1.0 × 10⁶ |
| caesium-137 | 30.08 years | beta, then a gamma | 3.2 × 10¹² | 1.4 × 10⁹ |
| lutetium-177 | 6.644 days | beta, then a gamma | 4.1 × 10¹⁵ | 8.3 × 10⁵ |
| polonium-210 | 138.4 days | alpha | 1.7 × 10¹⁴ | 1.7 × 10⁷ |
| radon-222 | 3.822 days | alpha | 5.7 × 10¹⁵ | 4.8 × 10⁵ |
| radium-226 | 1,600 years | alpha | 3.7 × 10¹⁰ | 7.3 × 10¹⁰ |
| thorium-232 | 1.40 × 10¹⁰ years | alpha | 4.1 × 10³ | 6.4 × 10¹⁷ |
| uranium-238 | 4.468 × 10⁹ years | alpha | 1.2 × 10⁴ | 2.0 × 10¹⁷ |
| flerovium-289 | about 2.4 s | alpha | never weighed | 3.5 |

: Seventeen nuclides. The half-lives are from the data service of the International Atomic Energy Agency [@iaealivechart2026], and the last two columns are computed from them with a year of 365.25 days. The set is in `data/P10/nuclides`.

Put the fourth column against the second one, as in @fig:clk-gram, and the order jumps out. *Gram for gram, the short-lived nuclide is the more active one.* It has the same number of atoms, give or take a factor of ten for their weight, but each of them goes sooner. A gram of iodine-131 has 370 billion times as many decays per second as a gram of uranium-238.

::: figure fig:clk-gram {fig=p10-03-becquerels-in-a-gram width=1}
Sixteen nuclides of the table: the activity of one gram against the half-life. Both axes have equal steps for equal factors. The points lie near one falling line, and how far they are from it is the work of the molar mass. Computed from the half-lives [@iaealivechart2026].
:::

Now go back to the two bottles. A gram of uranium-238 has 12,000 decays per second. A millionth of a gram of iodine-131 has $4.6\times 10^{9}$. The tiny amount wins by a factor of 370,000 today. After a year it has gone through 45 half-lives, and nothing that a counter could find is left. The gram of uranium still has its 12,000.

Which of the two is "more dangerous"? This table cannot tell. It has no line for the kind of ray, for the way into a body or for the time that a substance stays there. A long half-life by itself means that a substance is *weak* for its mass and that it is there for a long time. Both sides belong together (@mis:clk-long-is-dangerous).

## Potassium, from the fruit bowl {#sec:clk-banana}

::: example ex:clk-banana (A banana)
A hundred grams of raw banana have 358 mg of potassium, and a fruit of medium size has 118 g without its peel [@usdafdc2025]. So there are 0.42 g of potassium in it. Of the atoms of natural potassium 0.0117 percent are potassium-40 [@iaealivechart2026]. How many decays are there in one second?

*Atoms of potassium:* $0.4224/39.10 \times 6.022\times 10^{23} = 6.51\times 10^{21}$.

*Atoms of potassium-40:* $1.17\times 10^{-4}\times 6.51\times 10^{21} = 7.6\times 10^{17}$.

*Activity:* $\lambda N = 1.76\times 10^{-17}\ \mathrm{s}^{-1}\times 7.6\times 10^{17} = 13$ Bq.

*What it means.* Thirteen atoms decay in a banana in each second, and that has been so in each fruit that anybody ever ate. A person has about 140 g of potassium and with it some 4,400 decays per second (S13). The body keeps its potassium at a level, so one more banana hardly changes the number.
:::

::: figure fig:clk-two-bottles {fig=p10-03-check-grams-or-becquerels width=1}
Two bottles with the same activity, for @chk:clk-bottles. The nuclides are invented.
:::

::: check chk:clk-bottles
1. Both bottles of @fig:clk-two-bottles have 1000 Bq. In which one are more atoms, and by which factor?
2. Which bottle has the larger activity after ten days?
3. Somebody asks "how much is in it?" Name two different answers that are both right.
4. Without a calculator: a gram of nuclide X has the half-life 1 hour, a gram of nuclide Y the half-life 1000 hours. The mass numbers are alike. Which one is more active, and by which factor?
:::
