---
title: How a Limit Is Made
---

A number on a list says "allowed". But everything has an amount at which it does harm, water and salt too. So the real question is *how much*. Who can know this for a whole life of millions of people, before one of them has eaten it?

## The last dose without an effect {#sec:enm-last-dose}

Nobody may test on people how much of a new substance makes them ill. So the studies come from animals, and from cells. Several groups get different doses with their food, often for their whole life, and one group gets none. Then people look at everything that can be weighed, counted or seen through a microscope.

::: figure fig:enm-dose-effect {fig=e3-13-dose-without-effect width=1}
Six groups with rising dose, invented. In the first four groups no difference to the group without the substance was found. The fourth is the last dose without an effect. The curve between the points is a model.
:::

The highest dose at which nobody finds a difference is the starting point. Say it slowly: at which nobody *finds* one. Ten animals in a group will not show you what happens to one in a hundred. This is why the number of animals matters, and why a study with few of them gets more doubt added. The word "zero" does not stand anywhere in such a report.

Many substances have a curve with a flat piece like this. The body gets rid of a small amount, or it repairs what was done, and only above a certain dose it cannot keep up. For others no flat piece is known, and @sec:jdg-line-or-slope has shown what then becomes hard. We come back to them at the end.

## Ten times ten {#sec:enm-ten-times-ten}

From the last dose without an effect to a limit for people there are two gaps, and nobody has measured either of them. People are not rats. And people differ: there are children, old people and people who are ill. For each gap one divides by ten (@sec:jdg-two-roads).

::: definition def:enm-acceptable-daily-intake (Acceptable daily intake) {lean="none: a definition; the factors are an agreement"}
The **acceptable daily intake** is the amount of a substance, for each kilogram of the body, that a person can take in on *every day of a whole life* without a risk that is worth naming, as far as is known now. It is computed from the highest dose without an effect:
$$ \text{limit} = \frac{\text{dose without an effect}}{\text{safety factor}}, \qquad \text{safety factor} = 10 \times 10 = 100 \ \text{as a rule}. $$ {#eq:enm-limit}
For a substance that nobody wants in food, people call the same number a *tolerable* daily intake.
:::

This is no law of nature, although it has a formula. It is an agreement. A committee of the Council of Europe began with it in 1961, and the committee of the World Health Organization took it over [@wikipediaadi2026]. If more is known, the factor can become smaller. If a study is short or small, it becomes larger.

::: figure fig:enm-hundred {fig=e3-13-factor-of-a-hundred width=1}
Two steps of ten. The first goes from animals to people, the second from the average person to the one who feels it first. The numbers are those of aspartame, from [@jecfaaspartame1981].
:::

The picture uses real numbers. In 1981 the committee wrote down for aspartame: in the rat no toxic effect up to 4 g for each kilogram in a day. For people it wrote 40 mg [@jecfaaspartame1981]. Four grams are 4000 mg, and 4000 divided by 100 is 40. There is nothing more behind this famous number. In 2013 the European office went through all the studies again, those of the last thirty years too, and it stayed at 40 [@efsaaspartame2026].

::: example ex:enm-sweetener (Half a kilogram of sugar)
**How much sugar is as sweet as the limit of aspartame?** *A person has 60 kg. The limit is 40 mg for each kilogram and day, and aspartame is about 200 times as sweet as sugar [@efsaaspartame2026].*

*Solution.* The person may take in
$$ \qty{40}{mg/kg} \times \qty{60}{kg} = \qty{2400}{mg} = \qty{2.4}{g} $$
in a day. As sweet as this are $200 \times \qty{2.4}{g} = \qty{480}{g}$ of sugar. So the third guess was the right one.

*Check.* The food office of the United States counts in little packets, each as sweet as 8 g of sugar. For its own limit of 50 mg it finds 75 packets for a person of 60 kg [@fdasweeteners2025]. For 40 mg this makes $75 \times 40/50 = 60$ packets, and $60 \times 8 = 480$ g. The two ways agree. *What the sum does not say:* that somebody should come near this amount, or that a food with it is good for you. It only says how far away the limit is.
:::

::: example ex:enm-one-can (The share of one can)
**Which part of the limit is in one can?** *A can of a drink without sugar, 350 mL, has about 180 mg of aspartame [@wikipediaaspartame2026]. One person has 60 kg, a child has 20 kg.*

*Solution.* The intake for each kilogram is
$$ \text{intake} = \frac{\text{amount in the food}}{\text{body mass}}, $$ {#eq:enm-intake}
so 3 mg/kg for the grown person and 9 mg/kg for the child. Divided by 40 mg/kg this is 7.5 percent and 22.5 percent.

*Check.* The child has a third of the mass, so its share must be three times as large, and it is. The limit takes care of this by itself, because it is made for *each kilogram*. A label that names only the milligrams in a can leaves this step to you.
:::

::: figure fig:enm-slide {fig=e3-13-limit-is-not-a-cliff width=1 interactive=slide-the-limit}
Intake, limit and the dose without an effect on one scale. Each step is a factor of ten. Slide the amount in a glass, the number of glasses and the mass of the body, and watch where the intake stands. The amounts are for thinking. They are no advice.
:::

## No cliff at the line {#sec:enm-no-cliff}

What happens at the limit? Nothing. Look at the scale of @fig:enm-slide. At 39 mg nothing is known to happen, and at 41 mg nothing is known to happen. A hundred times further up lies the highest dose at which nothing was *found* in animals, and the first effect lies somewhere beyond it. The limit is a fence that stands far from the edge, and it stands there on purpose, because nobody knows exactly where the edge is.

It also speaks about each day of a life. One day above it is not what the number was made for. Thirty days below it do not cancel anything either. It is a yardstick for a habit.

And here is what the number does *not* promise.

- *It is not for everybody.* About some people the study of a group says nothing. Some are born with an illness, phenylketonuria, and must hold down one amino acid in all their food. Aspartame gives off this amino acid, so each label with it has the line "contains a source of phenylalanine" [@euregulation1169]. The limit does not hold for them [@efsaaspartame2026]. What they may eat is decided by their clinic. Allergies are not covered by such a limit either [@wikipediaadi2026].
- *It is not for mixtures.* It was made for one substance at a time.
- *It is not for ever.* For another sweetener, acesulfame K, the European office raised the limit from 9 to 15 mg/kg in April 2025, after it had seen new studies [@efsaaspartame2026].
- *It is no judgement about a food.* A drink far below each limit can still be no good idea for other reasons.

::: check chk:enm-over-the-limit
@fig:enm-check-over shows the intake of a person over 31 days. On one day it is above the limit.

1. A newspaper writes: "Poisoned! Limit exceeded." What does the limit really say about that day?
2. A friend says: "The mean is below the limit, so nothing in the world can happen." What is wrong here?
3. What would have to change in the picture before the office that sets the limits gets worried?
:::

::: figure fig:enm-check-over {fig=e3-13-check-over-the-limit width=1}
For @chk:enm-over-the-limit. The intake of 31 days, invented, and the limit.
:::

## When there is no flat piece {#sec:enm-no-flat-piece}

Some substances can change the genes of a cell. For these one hit may be enough in principle, and nobody can name a dose without any effect. So there is nothing to divide by a hundred, and *no* acceptable daily intake is set. Aflatoxin is such a substance (@sec:poisons-of-a-mould). The rule for it has other words: the intake is to be *as low as can reasonably be reached* [@efsaaflatoxins2026]. To see which case is more urgent, the office computes a distance. It divides a dose that did harm in animals by the dose that people get, and a small quotient means: look here first.

You see now why "is it below the limit?" is a good question for a sweetener and a poor one for a mould poison. For the second kind there are limits too, but they are of another sort. They say what can be *reached*, by careful farmers and by good sorting.
