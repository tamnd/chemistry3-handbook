---
title: The same river in five units
---

A litre of the Mississippi held some nitrate, as a mean over the year from October 1964 [@hem1985, Table 3]. Here is the amount, written five times:

| How it is written | Number |
| ----------------------------- | ------------- |
| mg/L of nitrate | 2.4 |
| ppm by mass | 2.4 |
| mg/L of nitrogen | 0.54 |
| mmol/L | 0.039 |
| meq/L | 0.039 |

Between the largest and the smallest number lies a factor of 60, and the water is the same. @fig:usi-three-views-one-litre has the litre, the ions in it and the numbers. Why does chemistry keep so many units for one thing? Is it only a bad habit?

::: figure fig:usi-three-views-one-litre {fig=f3-02-three-views-one-litre width=1}
One litre of the river. The cube in the middle has an edge of 100 nm. It holds about 23 nitrate ions among 33 million water molecules, which are not drawn. The other ions are not drawn either.
:::

Each unit answers a question that the others do not. In this section you meet the questions one after the other, and each time one factor brings you from the one unit to the next.

## Grams or moles? {#sec:usi-grams-or-moles}

At the beginning two meters looked at the sugar in the blood of one finger. One showed 100 and the other 5.6. By now you know what to ask: 100 of what, in how much of what? The sugar is glucose. A page for readers in the United States gives it in mg/dL [@niddk2026], and a page for the United Kingdom in mmol/L [@diabetesuk2026]. The first meter weighs the glucose, and the second counts it.

From a mass to a count there is only one way, and it goes through the molar mass.

::: derivation der:usi-mass-to-amount (From mg/L to mmol/L) {lean="none: a unit is changed by a fraction that is one, and nothing is left to prove"}
Let a litre hold $\gamma$ milligrams of a substance with the molar mass $M$, in g/mol. First look at the molar mass itself. Divide its top and its bottom by 1000, and nothing changes:
$$ \frac{M\ \text{g}}{\text{1 mol}} = \frac{M\ \text{mg}}{\text{1 mmol}}. $$
So the number that you know in g/mol is also the number in mg/mmol. Now put it into the line in such a way that the milligrams leave:
$$ \frac{\gamma\ \text{mg}}{\text{1 L}}\times\frac{\text{1 mmol}}{M\ \text{mg}} = \frac{\gamma}{M}\ \text{mmol/L}. $$ {#eq:usi-mass-to-amount}
Milligrams in a litre divided by the molar mass are millimoles in a litre.
:::

::: example ex:usi-glucose (Two meters, one finger)
Glucose, $\ce{C6H12O6}$, has 180.16 g/mol. A decilitre is a tenth of a litre, so 100 mg/dL needs two factors:
$$ \frac{\qty{100}{mg}}{\text{1 dL}}\times\frac{\text{10 dL}}{\qty{1}{L}}\times\frac{\qty{1}{mmol}}{\qty{180.16}{mg}} = \qty{5.55}{mmol/L}. $$
A display with one decimal place shows 5.6. The two drops are equally sweet, and @fig:usi-glucose-two-countries shows both displays on one scale.

**Backwards, as a test.** $5.6\times180.16/10 = 101$ mg/dL. It is not 100, because the second meter has rounded.
:::

::: figure fig:usi-glucose-two-countries {fig=f3-02-glucose-two-countries width=1}
One scale for the glucose in a litre of blood, with two rulers. A step of 18.0 on the upper ruler is a step of 1 on the lower one.
:::

The factor 18.0 belongs to glucose and to nothing else. For cholesterol, which has 387 g/mol, the same two units are linked by 38.7. A factor between mg/dL and mmol/L that has no name beside it is as dangerous as 1.77.

## The ion, or the nitrogen in it? {#sec:usi-as-nitrogen}

The limit for nitrate in tap water is 10 mg/L in the United States [@epadrinking2026] and 50 mg/L in England [@dwi2026]. Is England five times as generous?

Read the line in the American table to its end. It says "nitrate (measured as nitrogen)". The laboratory finds the nitrate, but it writes down only the mass of the nitrogen atoms. The oxygen is left out. How large is the difference? One nitrate ion has one nitrogen atom, 14.007 of its 62.004 g/mol (@fig:usi-nitrate-and-its-nitrogen):
$$ \frac{\qty{62.004}{g}\ \text{of nitrate}}{\qty{14.007}{g}\ \text{of nitrogen}} = \qty{4.427}{}. $$

::: figure fig:usi-nitrate-and-its-nitrogen {fig=f3-02-nitrate-and-its-nitrogen width=0.8}
Of the mass of a nitrate ion 22.6 percent is nitrogen. A result "as nitrogen" counts only this part.
:::

::: example ex:usi-nitrate (Two laws side by side)
**The American limit, as nitrate.** $\qty{10}{mg/L}\times4.427 = \qty{44.3}{mg/L}$ of nitrate.

**The English limit, as nitrogen.** $\qty{50}{mg/L}/4.427 = \qty{11.3}{mg/L}$ of nitrogen.

So the two limits are nearly the same, 44 and 50. Now a well has 30 mg/L of nitrate, which is 6.8 mg/L as nitrogen. It is below both limits. But a report that says "nitrate: 30 mg/L" and no more looks three times too high to a reader who thinks of the 10. The other mistake is worse. A well with 30 mg/L *as nitrogen* is above both limits (@fig:usi-same-tap-two-laws), and somebody who thinks of the 50 lets it pass.
:::

::: figure fig:usi-same-tap-two-laws {fig=f3-02-same-tap-two-laws width=1}
Two wells and two limits, all in mg/L of nitrate. Both reports say "30 mg/L". The first means the ion, and the second means the nitrogen in it. Limits: [@epadrinking2026; @dwi2026].
:::

Why would anybody leave out the oxygen? Because nitrogen changes its partners. In soil and in water bacteria turn ammonium into nitrite and nitrite into nitrate. The oxygen comes and the hydrogen goes, so the mass of the ions changes, and the nitrogen stays the same. Whoever follows the nitrogen of a field through a river can add up milligrams of nitrogen, and the sum has a meaning. The words "as nitrogen" are a good unit with a bad habit: they get lost on the way. The English table puts them into the unit itself, $\mathrm{mg\,NO_3/L}$, and there they cannot get lost.

## Ions or charges? {#sec:usi-ions-or-charges}

The last unit of the table is meq/L, and hospitals and water laboratories use it. A [milliequivalent]{.idx} of an ion is a millimole of its *charge*. One nitrate ion has one charge, so the number was the same as in mmol/L. For a calcium ion with its two charges it is twice as large:
$$ \frac{\qty{38}{mg}}{\qty{1}{L}}\times\frac{\qty{1}{mmol}}{\qty{40.08}{mg}}\times\frac{\text{2 meq}}{\text{1 mmol of }\ce{Ca^2+}} = \qty{1.90}{}\ \text{meq/L}. $$

Look at @fig:usi-mass-to-charge. Three equal masses are three different numbers of ions, and the charge changes their order: sodium leads by count, and calcium by charge.

::: figure fig:usi-mass-to-charge {fig=f3-02-mass-to-charge width=1}
Forty milligrams of three ions. Each disc is a tenth of a millimole. Sodium has the most ions, and calcium has the most charge.
:::

::: example ex:usi-saline (Three numbers on one bag)
The drip bag of @sec:usi-below-the-line has 9.0 g of sodium chloride in a litre, and 58.44 g/mol gives
$$ \frac{\qty{9.0}{g/L}}{\qty{58.44}{g/mol}} = \qty{0.154}{mol/L} = \qty{154}{mmol/L}. $$
The label says 154 mEq of sodium, 154 mEq of chloride and 308 mOsmol in a litre [@dailymed2024]. All of it agrees. The salt falls apart into two ions with one charge each, so there are 154 milliequivalents of each sort. The last number counts all particles, whatever they are, and there are twice 154 of them.
:::

## Three orders {#sec:usi-three-orders}

What is the most important ion in the Mississippi? @fig:usi-river-in-five-units gives three answers.

::: figure fig:usi-river-in-five-units {fig=f3-02-river-in-five-units width=1 interactive=river-in-five-units}
The six main ions in a litre of the Mississippi, (a) by mass, (b) by count and (c) by charge. The ions keep their places, and the bars change. Data: `data/P2/rivers-hem-1985`, from [@hem1985, Table 3].
:::

By mass it is hydrogencarbonate, with 44 percent of the six together, and sulfate comes second. Count the ions, and sulfate falls to the fifth place, because each of its ions is heavy. Count the charges, and calcium is at the top, a little above hydrogencarbonate. Nothing has happened in the river. We have asked three questions.

| Your question | The unit |
| ----------------------------------------------- | ------------- |
| How many grams of salts does a litre carry?     | mg/L |
| What can react with what? | mmol/L |
| Is an ion missing in the list? | meq/L |
| Where does the nitrogen go? | mg/L of nitrogen |
| How do I say it in a report on drinking water? | the unit of the law, in full |

The third line is the test with the balance of the charges, and in P2 you did it for this river (@lab:sol-charge-balance). It works in meq/L and in no other unit, because only plus and minus charges must be equal. Milligrams of plus and milligrams of minus need not be, and neither need the counts.

So the five units are not a bad habit. A bad habit is to give the number and to keep the question for yourself.

::: check chk:the-same-river-in-five-units
1. The river has 24 mg/L of chloride, with 35.45 g/mol. Give it in mmol/L and in meq/L.
2. Ammonium has 18.04 g/mol. By which number do you multiply "ammonium as nitrogen" to get ammonium?
3. A friend changes 5.0 mmol/L of cholesterol into mg/dL with the factor 18. What is wrong, and how far off is the result?
4. Two ions have one charge each and different molar masses. Between which two of the units mg/L, mmol/L and meq/L can their order never change?
:::
