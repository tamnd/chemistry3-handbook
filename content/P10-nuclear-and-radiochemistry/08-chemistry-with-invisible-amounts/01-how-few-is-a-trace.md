---
title: How Few Is a Trace?
---

A counter can hear a thousand atoms fall apart in one second. This sounds like a crowd. So a learner thinks of an active solution as a solution of something, a little weaker perhaps than the ones in a beaker at school. *A small amount does the same as a large one, only less of it.* This sentence has a hole, and the hole is in the word "small". Let us count.

## Atoms behind an activity {#sec:inv-count-atoms}

In Chapter 3 the activity was the number of atoms times the chance of each to change in the next second. Turn this around, and the counter tells you how many atoms there are:

$$ N = \frac{\mathcal{A}}{\lambda} = \mathcal{A}\, \frac{t_{1/2}}{\ln 2}. $$ {#eq:inv-atoms}

Read it in words. A nuclide with a long half-life changes slowly, so for the same clicks you need more atoms. Take six nuclides, and give each of them an activity of 1 MBq, a million decays per second.

| Nuclide | Half-life | Atoms behind 1 MBq | Their mass |
| --- | ---: | ---: | ---: |
| fluorine-18 | 109.8 min | $9.5 \times 10^{9}$ | 0.28 pg |
| technetium-99m | 6.007 h | $3.1 \times 10^{10}$ | 5.1 pg |
| indium-111 | 2.805 d | $3.5 \times 10^{11}$ | 65 pg |
| iodine-131 | 8.025 d | $1.0 \times 10^{12}$ | 0.22 ng |
| strontium-90 | 28.91 years | $1.3 \times 10^{15}$ | 0.20 µg |
| carbon-14 | 5,700 years | $2.6 \times 10^{17}$ | 6.0 µg |

The half-lives are from the Live Chart of Nuclides [@iaealivechart2026], and the rest is @eq:inv-atoms. A picogram (pg) is a millionth of a millionth of a gram, and a nanogram (ng) is a thousand of them.

::: figure fig:inv-behind-a-click {fig=p10-08-atoms-behind-a-click width=1}
Atoms behind one becquerel for the same six nuclides. Each line of the axis stands for a thousand times more than the last one. The height of the bar is the half-life, told in another unit. The sign at the foot names the ray, and EC is electron capture.
:::

The six samples make the same number of clicks. In @fig:inv-behind-a-click they differ by a factor of 27 million. *An activity is no amount.* Whoever hears "one megabecquerel" must ask "of what?" before the word "small" has a meaning.

::: check chk:inv-less
Three bottles stand in @fig:inv-check-less. Each holds the same activity.

1. Which bottle holds the fewest atoms, and which the most?
2. A second counter finds half of the decays that the first one finds. Does this change your order?
3. The label of a fourth bottle says "1 µg". Which other thing must you know before you can say how loud it is?
:::

::: figure fig:inv-check-less {fig=p10-08-check-which-is-less width=1}
For @chk:inv-less. Three bottles with one activity and three half-lives.
:::

## Beside a grain of salt {#sec:inv-beside-salt}

A number such as $10^{12}$ says nothing until something stands beside it. So put a grain of table salt beside it. A cube with an edge of 0.3 mm is a grain that you can still feel between two fingers. It weighs 0.06 mg, and it has $6 \times 10^{17}$ pairs of a sodium ion and a chloride ion.

::: figure fig:inv-scale-of-small {fig=p10-08-scale-of-small width=1}
A scale of small things, in atoms or pairs of ions, with one line for each power of ten thousand. Above it the grain of salt and the atoms in the tables of this section. Each sample has 1 MBq.
:::

With carbon-14, 1 MBq is less than half of a grain. With technetium-99m you would have to cut the grain into twenty million pieces and take one. No balance feels such a piece, and no eye sees it.

In her Nobel lecture of 1911 Marie Curie found a name for it. She spoke of "an entirely separate kind of chemistry for which the current tool we use is the electrometer, not the balance, and which we might well call the chemistry of the imponderable" [@curielecture1911]. *Imponderable* means that it cannot be weighed. For polonium she had the activity, and she had no gram of it.

## The other chemistry of a trace {#sec:inv-concentration}

Now put the atoms into water. This is where a trace begins to behave in its own way, because the chemistry of a solution goes by *concentrations*.

::: example ex:inv-how-dilute (How dilute is 1 kBq?)
*The question.* A small bottle holds 10 mL of water with 1 kBq of barium-140. The half-life is 12.751 days [@iaealivechart2026]. What is the concentration?

*Guess first.* A school solution has about 0.1 mol/L. Is this one a thousand times weaker? A million times?

*Work.* The half-life is $12.751 \times 86\,400\ \mathrm{s} = 1.102 \times 10^{6}\ \mathrm{s}$. With @eq:inv-atoms
$$ N = 1000\ \mathrm{s^{-1}} \times \frac{\qty{1.102}{} \times 10^{6}\ \mathrm{s}}{\qty{0.6931}{}} = \qty{1.6}{} \times 10^{9}. $$
Divide by the number of Avogadro, and you have $2.6 \times 10^{-15}$ mol. In 10 mL this gives
$$ c = \frac{\qty{2.6}{} \times 10^{-15}\ \mathrm{mol}}{\qty{0.010}{}\ \mathrm{L}} = \qty{2.6}{} \times 10^{-13}\ \mathrm{mol/L}. $$

*Look back.* This is almost a million million times weaker than the school solution. The counter hears a thousand atoms per second, and yet the bottle is, for all purposes of a balance, a bottle of water.
:::

Pure water at 25 °C holds hydrogen ions at $10^{-7}$ mol/L, from the water itself. The barium of the example is about 400,000 times rarer than these. *In a solution of a trace nearly everything else is more plentiful than the trace.* The ions that the glass gives off are more plentiful, and so are the impurities of the best acid on the shelf. The next section shows that the glass itself is, too.

::: figure fig:inv-three-views {fig=p10-08-three-views-a-trace width=1}
A trace in three views. What you see: a drop as clear as water. What is there: a few active atoms, and some of them sit on the wall. What we write: a share, for shares are what a counter can compare.
:::

The third view in @fig:inv-three-views explains how chemists speak about traces. They seldom write a concentration. They write *shares*: 40 percent on the glass, 60 percent in the water. A counter gives a share at once, as a quotient of two rates, and the unknown number of atoms drops out.
