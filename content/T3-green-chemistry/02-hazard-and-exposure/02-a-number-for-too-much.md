---
title: A number for too much
---

"There is something in the air" is a feeling. "There are 10 milligrams in each cubic metre" is a fact, and you still do not know whether to open the window. You need a second number next to it: how many may be there?

## Divide the one by the other {#sec:hzx-divide}

::: definition def:hzx-hazard-quotient (Hazard quotient) {lean="none: a definition"}
The **hazard quotient** of a substance, for one group of people, is their exposure divided by the limit for them:
$$ \mathrm{HQ} = \frac{\text{exposure}}{\text{limit}} . $$ {#eq:hzx-hq}
Both numbers must be for the same way into the body and for the same span of time, and they must have the same unit. The quotient has no unit.
:::

The unit cancels, and this is the good part. Milligrams of one vapour cannot be compared with milligrams of another. But "0.4 of what is allowed" and "0.8 of what is allowed" stand on one scale.

What do you need for it? Two inputs. The first comes from a room, a pump and a balance. The second comes from a table that somebody else has written. And what is left out? Everything that has no limit, everybody whom the limit did not have in mind, and all other substances in the same air.

::: figure fig:hzx-quotient-as-a-bar {fig=t3-02-quotient-as-a-bar width=1}
Three rooms, each with another vapour. The upper bar is the exposure, the lower one is the limit. In milligrams the third room is the worst. In quotients it is the best. The numbers are invented.
:::

Where does the exposure come from, if nobody has measured? Often you can estimate it with the box from the start of this chapter. Let a leak bring the mass $G$ into the air each hour. The room has the volume $V$, and its air is changed $n$ times an hour. When the amount stands still, as much leaves as comes in. In an hour $nV$ cubic metres leave, and each carries the mass $c$. So

$$ c = \frac{G}{n\,V} . $$ {#eq:hzx-steady}

::: example ex:hzx-a-room-with-a-leak (A room with a leak)
*The question.* A badly closed can loses 1 g of vapour an hour. The room has 50 m³, and its air is changed twice an hour. The limit for a working day is 25 mg/m³. How large is the quotient, and what if the air is changed only once an hour? All numbers are our round numbers.

*A guess first.* A gram is about as much as a paper clip. That sounds like nothing.

*Two changes.* In an hour $2\times 50 = 100$ m³ of air leave, and they have to carry 1000 mg. That is 10 mg/m³, and $\mathrm{HQ} = 10/25 = 0.4$.

*One change.* Now only 50 m³ leave. So each has to carry 20 mg, and $\mathrm{HQ} = 0.8$.

*Look back.* Nobody spilled anything, nobody smells a disaster, and a paper clip of vapour an hour brings the room close to its limit. Half the air means twice the quotient. The can was the same.
:::

::: figure fig:hzx-room-fills {fig=t3-02-hzx-room-fills width=1 interactive=hzx-room-fills}
The room of @ex:hzx-a-room-with-a-leak during a shift, from fresh air at the start. Computed for well-mixed air. In the moving figure you choose the leak and the change of air.
:::

The room does not jump to its final value (@fig:hzx-room-fills). It climbs, fast at first and then slower and slower. With two changes an hour 90 percent is reached after 1.2 hours, and with one change after 2.3. You derive this in @exr:hzx-ninety-percent.

And look what the sum has assumed: that the air is well mixed. Beside the can it is not. There the nose of the person who works is, and there the vapour is thickest. F2 showed how large the difference can be (@sec:eha-room). So @eq:hzx-steady gives the mean of the room. The person at the bench can have several times as much.

## Where the limit comes from {#sec:hzx-where-limit}

::: figure fig:hzx-where-a-limit-comes-from {fig=t3-02-where-a-limit-comes-from width=1}
From an effect to a limit, on a scale with steps of ten. The points are invented. The last dose without a sign is 100, and the limit is 1.
:::

E2 told the story of the two tens, so here is the short form (@sec:jdg-two-roads). Somebody looks for the highest dose at which no sign of harm was found. Then he divides by ten for what differs between an animal and a person, and by ten again for what differs between people. What stands in the table is the result (@fig:hzx-where-a-limit-comes-from).

So between the limit and the first sign lies a gap. How wide? For our invented substance a hundred. For a real one the gap can be ten, or a thousand, or it can be missing. Then the limit is only as good as the people who wrote it.

They wrote the first ones in a hurry.

::: figure fig:hzx-history-first-limits {fig=t3-02-history-first-limits width=1}
Sixty years of first limits. Dates from Borak and Brosseau [@borak2015].
:::

The first known limit for the air of a workplace is from 1883. The scientist Max Gruber studied carbon monoxide on animals and on himself. Nobody should do that again: this gas has no colour and no smell, and it kills [@epaco2026]. In 1921 an office for mines in the United States printed a paper with 33 substances. In 1945 Warren Cook collected 132 chemicals into one list. His reasons for all of them filled ten pages [@borak2015].

Some of these reasons are still worth reading. For one gas the animals had shown nothing after eight hours, and nobody had tested longer. So the list says that a value of 100 parts in a million "is arbitrarily suggested" [@borak2015]. That is honest. But in a table a suggestion looks the same as a measurement. A later study looked behind a well-known list of limits. For 15 substances the reasons rested only on unpublished messages from companies [@castleman1988].

::: figure fig:hzx-limits-move {fig=t3-02-limits-move width=1}
Limits for benzene in the air of workplaces in the United States, on a scale with steps of ten. They come from different bodies, so they are points and not one line. The ring is a limit of 1978 that a court did not allow [@benzenecourt1980; @morton2022].
:::

A limit can also move. @fig:hzx-limits-move shows benzene, a liquid that is in petrol and was in many solvents [@benzenecourt1980]. In 1946 100 parts in a million counted as safe. In 1969 a common standard had 10 [@benzenecourt1980]. The list of the hygienists, which began with 100, has 0.5 since 1997 [@morton2022]. In 51 years the number fell to one two-hundredth.

Did benzene get worse? Not by one atom. What changed was the list of harms that people looked for. The early limits were made against the harm that shows soon, after short exposures [@borak2015]. That the same vapour can cause leukemia, years later, was called proved in 1976 [@benzenecourt1980].

So write a year beside each limit that you use. And read "below the limit" as "below what was known in that year".

## No wall at one {#sec:hzx-no-wall}

What happens when the quotient goes from 0.9 to 1.1? In a law, much. In a body, hardly anything.

::: figure fig:hzx-two-numbers-with-tails {fig=t3-02-two-numbers-with-tails width=1}
Two numbers with tails. Left hill: what different people in one workshop breathe in on different days. Right hill: the amount from which single people feel a first sign. Both are invented. The means lie far apart, and the tails still meet.
:::

Both inputs of the quotient are spread out (@fig:hzx-two-numbers-with-tails). The exposure is a mean over a room, a day and a team. One of them stands beside the can. The limit is one number for people who are all different.

- *0.9 is no peace.* The mean hides the one at the can, and the measurement can be off by a third. If you measured on a windy day, you know nothing about January.
- *1.1 is no death.* The limit lies below the dose with the first sign, often far below. A quotient of 1.1 says: change something here, and look again.

The environment office of the United States uses this quotient for the air of whole towns. It puts the matter in one sentence. Above 1 the chance of harm grows, "but we do not know by how much" [@epaairtox2026]. The office uses the quotient only for harms other than cancer. For cancer it estimates a chance over a whole life.

A quotient of 0.8 is therefore not "80 percent of a harm", and it is not a chance. It is a distance from a line. It is good for *ordering* things: which room first, which substance first. And that is just what you need when you have ten rooms and one ventilation engineer.

May you add two quotients when two vapours are in the same air? Sometimes. The office adds them if both act on the same organ, and it calls the sum the hazard index [@epaairtox2026]. A sum above 1 does not yet mean that harm is likely. The office then looks at the single case. If one makes the eyes water and the other harms the liver, the sum has no meaning. You try it in @exr:hzx-two-mild-leaks.

::: figure fig:hzx-check-quotient {fig=t3-02-check-quotient width=1}
For question 2. The same vapour in three rooms over one shift. The broken line is the limit.
:::

::: check chk:a-number-for-too-much
1. An exposure is 6 mg/m³ and the limit is 15 mg/m³. Compute the quotient. What have you *not* learned?
2. Look at @fig:hzx-check-quotient. Which room would you look at first, and at which hour? In which room is the mean over the shift a bad guide?
3. A limit was 50 in 1960 and is 5 today. Somebody says: "So the workers of 1960 were all ill." What is missing in this sentence?
:::
