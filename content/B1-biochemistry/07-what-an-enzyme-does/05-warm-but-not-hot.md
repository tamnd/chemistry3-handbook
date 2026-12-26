---
title: Warm but not hot
---

Milk keeps longer in the fridge, and an egg does not digest itself in the pan. Both have to do with enzymes. In the first case the enzyme is too slow. In the second case it is gone. So somewhere between them there must be a best temperature. Is there one?

## Two effects that fight {#sec:enz-two-effects}

You know both effects from Volume P2 (@sec:cat-too-warm). Warmth helps each molecule over the hill, and it opens the fold. Now put them into one formula. The rate is the product of two things: how fast a folded enzyme works, and which share of the enzymes is folded.

We take an invented enzyme with a hill of \qty{50}{kJ/mol} that is half unfolded at 55 °C (@fig:enz-warm-hot). From 25 °C on it gets faster, 1.4 times at 30 °C and 2.6 times at 40 °C. At 50 °C it is 4.0 times as fast as at 25 °C, and 15 percent are unfolded already. Ten degrees higher, only one in six is still folded, and the rate is a third of what it was. At 70 °C hardly any rate is left.

::: figure fig:enz-warm-hot {fig=b1-07-warm-then-hot width=1}
The rate of one folded enzyme rises with the temperature, and the share of folded enzymes falls. Their product has a peak. An enzyme invented for this page, with the rate at 25 °C as 1. Computed.
:::

Look at the shape. The left side rises slowly, and the right side falls like a cliff. You know why from Chapter 5 of this volume: many weak contacts hold the fold, and they give way together. The hill of the reaction is one step, and the unfolding is hundreds of small ones at once.

The peak is *not* a property of the enzyme and nothing else. Many proteins that have unfolded in heat clump and never come back, and that takes time. After ten minutes the peak stands lower and further to the left than after ten seconds. When a book says "best at 37 °C", ask how long they waited.

And an enzyme from a hot spring? It has the same twenty amino acids, and more contacts that hold the fold. Its cliff is further to the right. For washing powder, people look for enzymes that stay folded in warm water, and also for some that are fast in cold water (@exr:enz-washing).

## The right charge {#sec:enz-right-charge}

Vinegar on an apple is not warm, and still the cut stays white for longer. What does acid do to an enzyme?

Go back to the triad. Histidine can take the H of serine only if its nitrogen has a *free* pair. In acid the ring already has a proton and is positive. Then it can take no other, and act 1 does not begin. You can compute which share of the histidine is ready. In a chain its $\mathrm{p}K_\mathrm{a}$ is 6.54 [@thurlkill2006]. At pH 7.2 it is free in 82 percent of the enzymes, at pH 6 in 22 percent and at pH 5 in 3 percent.

Many enzymes need a second group *with* its proton at the same time. Then the rate falls on the other side too, when this proton goes (@fig:enz-bell). Let an invented enzyme need a histidine without a proton (6.54) and a lysine with one (10.40). The share of enzymes with both is
$$ s = \frac{1}{1 + 10^{\qty{6.54}{} - \mathrm{pH}}} \times \frac{1}{1 + 10^{\mathrm{pH} - \qty{10.40}{}}} . $$ {#eq:enz-bell}

::: figure fig:enz-bell {fig=b1-07-ph-bell width=1}
The share of enzymes that have histidine without its proton (rising line) and lysine with its proton (falling line), and the product of the two. For an enzyme invented for this page, with the values of a group in a chain. Computed.
:::

This curve is called a *bell*. Its middle is halfway between the two values, at pH 8.47, and there 98 percent of the enzymes are ready. At pH 6.54 it is one half, and at 10.40 again. So from a measured bell you can read two numbers, and they hint at which side chains do the work. A value near 6.5 makes one think of histidine. It is a hint and no proof, because a neighbour can move the value (Chapter 3 of this volume).

Two things happen on the way to a pH near 1, and one should not mix them up. First the working group gets a wrong proton. This can be undone: go back to the right pH, and the enzyme works again. Further out the whole protein gets so many equal charges that the fold opens. Then going back may not help.

*Pepsin* shows how far a best pH can lie from 7. It works in the stomach and is best at a pH between 1.5 and 2.5. From pH 6.5 on it does nothing, and it is spoiled for good only near pH 8 [@wikipediapepsin2026]. At its place of work there are two aspartates and no triad [@wikipediaasparticprotease2026], and one of them must keep its proton. In a chain the $\mathrm{p}K_\mathrm{a}$ of aspartate is 3.67 [@thurlkill2006]. So near pH 2 most of these side chains have their proton, and at pH 7 nearly none has. For a group like this, acid is the right water.

::: check chk:warm-but-not-hot
1. An enzyme is cooled from 40 to 4 °C and warmed again. Another one is heated from 40 to 90 °C and cooled again. Which one works afterwards, and why?
2. At which pH is the invented enzyme of @eq:enz-bell as good as at pH 7.54?
3. An enzyme has its best pH at 5. Can its working group be a histidine that must be without its proton?
4. A label says "best at 60 °C". What do you want to know before you believe it?
:::
