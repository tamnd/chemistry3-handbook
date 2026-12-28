---
title: Weigh by Dilution
---

The balance likes to have everything on its pan. But often you cannot collect everything. Most of the substance is in the leaves, on the glass, in the washing water. Can you know the mass of a thing when you hold only a crumb of it? You can, if you have a marked portion.

## How many fish are in the lake? {#sec:inv-lake}

You cannot empty a lake to count its fish. So you catch 60 of them, put a small mark on each, and let them go. You wait until they have swum about. Then you catch 40 fish, anywhere, and look: 8 of them have a mark. Eight of forty is one of five. So the marked ones are one fifth of *all* fish, and there are about $5 \times 60 = 300$ in the lake.

::: figure fig:inv-lake {fig=p10-08-fish-in-a-lake width=1}
Mark, mix, look at a few. The share of marked fish in the net is the share of marked fish in the lake. You never see the rest.
:::

Look at what was *not* needed. You did not need to know how good the net is. You did not need to catch the same 60 again. And if half of the net tears on the way to the shore, the answer does not change, for it is the *share* that speaks. In the lab of this chapter you do it on paper (@lab:inv-fish-and-beans).

## The same with atoms {#sec:inv-dilution}

The fish are now molecules of one substance, and the mark is a radioactive atom in it. Before the experiment you know two things about the marked portion: its mass $m_\mathrm{s}$, and how many decays per second each milligram of it shows. We write this second quantity $\mathcal{A}_\mathrm{s}$, the activity for each mass. You add the portion to the sample and mix until every drop is like every other. Then you take a clean crumb of the substance, weigh it, and count it. It shows $\mathcal{A}_\mathrm{m}$, less than before, since the plain substance has thinned it.

::: figure fig:inv-dilute {fig=p10-08-dilute-and-count width=1}
The same picture with molecules. The marked portion goes into the unknown one, all is mixed, and a small clean part is weighed and counted.
:::

::: derivation der:inv-dilution (A mass from two activities) {lean="none: one balance, solved for one unknown"}
No mark is lost by mixing. The activity before is $m_\mathrm{s} \mathcal{A}_\mathrm{s}$, and it sits in the marked portion. After the mixing the same activity is spread over the mass $m + m_\mathrm{s}$, where $m$ is what we search for:
$$ m_\mathrm{s}\, \mathcal{A}_\mathrm{s} = (m + m_\mathrm{s})\, \mathcal{A}_\mathrm{m}. $$
Divide by $\mathcal{A}_\mathrm{m}$ and take $m_\mathrm{s}$ to the other side:
$$ m = m_\mathrm{s} \left( \frac{\mathcal{A}_\mathrm{s}}{\mathcal{A}_\mathrm{m}} - 1 \right). $$ {#eq:inv-dilution}
Only the quotient of the two activities counts. So any detector will do, as long as it sees the same part of the decays both times.
:::

::: example ex:inv-dilution (Thirty milligrams that nobody collected)
*The question.* To a sample are added 10 mg of the marked substance, which shows 1,000 counts per minute for each milligram. After mixing, a clean portion shows 250 counts per minute for each milligram. How much of the substance was in the sample?

*Guess first.* The activity for each milligram has fallen to a quarter. So is the answer 40 mg?

*Work.* By @eq:inv-dilution
$$ m = 10\ \mathrm{mg} \left( \frac{1000}{250} - 1 \right) = 30\ \mathrm{mg}. $$

*Look back.* The whole is four times the marked portion, 40 mg. But 10 mg of the 40 came out of our own hand. The minus one takes them off again.
:::

This is *not* a chemical yield, though it is a near relative. In @ex:inv-with-carrier we knew the mass and searched for the activity. Here we know the activity and search for the mass.

## Losses that do not matter {#sec:inv-loss-free}

Suppose that you spill a third of the mixture. The crumb that you count is still like the rest, and so $\mathcal{A}_\mathrm{m}$ is the same. *After the mixing you may lose as much as you like.*

::: figure fig:inv-loss {fig=p10-08-loss-does-not-matter width=1}
The mass found against the share that was lost on the way, for the sample of @ex:inv-dilution. The filled discs show what @eq:inv-dilution gives. The open rings show what somebody finds who collects the substance and puts it on a balance. Computed for an invented sample.
:::

But three conditions stand behind this gift.

- *The mixture must be complete.* Marked fish that stay together in one bay spoil the count.
- *The mark must be in the same chemical form.* If the sample holds a metal bound in a molecule and the marked metal is free, the two do not go the same way.
- *The marked portion must come in before the losses.* What was lost before is lost for good, and no equation will bring it back.

And the marks must not wander from one molecule to another. That is a question for the next chapter.

::: check chk:inv-dilution
In each row of @fig:inv-check-dilution one number is missing.

1. Fill the four gaps.
2. In which row is the result hard to trust, although the arithmetic is right? Think of small changes in the count.
:::

::: figure fig:inv-check-dilution {fig=p10-08-check-mass-by-dilution width=1}
For @chk:inv-dilution. Four samples with one gap each. Invented.
:::

## The mark need not decay {#sec:inv-heavy-water}

How much water is in a person? No balance can say it. George de Hevesy came to such questions in the 1930s with *heavy water*, in which the hydrogen has one neutron more. It is not radioactive. A person drank water with a little of it, and the heavy water in what the body gave back told how long a water molecule stays: 13.5 days on average, some for minutes and some for months [@hevesy1944].

The same idea works for the amount. In Nyeri County in Kenya researchers wanted to know how the bodies of women change when they use a hormone against pregnancy. The women drank a small measured portion of heavy water. Some hours later the share of heavy hydrogen in their saliva told how far it had been thinned. This gives the water in the whole body, and from it the mass without fat and the mass of fat [@langat2025]. The fish are water molecules, the lake is a person, and the net is a little saliva.

In a mass spectrometer any atom of a rarer kind can be the mark. This is how the most trusted measurements of small amounts are made today, and Volume A11 will take the idea to its end. The radioactive mark was the first, because it could be counted when nothing else could.
