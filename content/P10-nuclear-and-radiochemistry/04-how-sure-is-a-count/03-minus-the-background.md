---
title: Minus the background
---

Take the stone away. Put it into another building, close the door, and start the counter once more. It still clicks.

## Where the clicks come from {#sec:sur-walls}

An empty room is not empty for a counter. Bricks, concrete and the ground hold a little potassium, uranium and thorium, as almost all stones do. The daughters of the uranium leak into the air as radon and settle as dust. From the sky come muons, heavy cousins of the electron, which are made high above us and go through a roof as if it were paper [@wikipediabackgroundradiation2026]. The counter itself is made of metal and glass, and these hold traces too. You also send a few rays. In your own body about 4400 atoms of potassium-40 decay in each second (@sec:dec-you).

::: figure fig:sur-where-background {fig=p10-04-where-the-background-lives width=1}
Where the clicks of an empty counter come from: the sky, the walls and the ground, the air, and the counter itself.
:::

::: definition def:sur-background (Background count) {lean="none: a name for a measurement"}
The **background count** is what a counter shows when everything is as in the measurement, only the sample is missing. Its rate is $r_\mathrm{b}$.
:::

*Everything as in the measurement* is a strong demand. The same place, the same distance to the wall, the same holder, and the same day if possible, for the radon in a room changes from day to day. An empty holder belongs into the counter, because the holder also keeps some rays of the table away. In chemistry you call this a blank, and the rules for a good one are the same.

## Take it away, and pay for it {#sec:sur-take-away}

With the sample the counter shows $n_\mathrm{g}$ clicks in the time $t_\mathrm{g}$. The index stands for "gross", the whole. Without the sample it shows $n_\mathrm{b}$ in the time $t_\mathrm{b}$. What the sample gives is the net rate:
$$ r = r_\mathrm{g} - r_\mathrm{b} = \frac{n_\mathrm{g}}{t_\mathrm{g}} - \frac{n_\mathrm{b}}{t_\mathrm{b}} . $$ {#eq:sur-net-rate}

The numbers are subtracted. What about the doubts? Two people who throw dice can both be unlucky at the same time, or one bad and one good throw can cancel. So doubts of independent counts do not cancel for sure and do not add in full. Their *squares* add, both for a sum and for a difference (@eq:sca-squares-add).

::: derivation der:sur-net (The doubt of a net rate) {lean="none: the general rule of F3 with two roots put in"}
*We need:* two counts that know nothing of each other, and times without a doubt.

1. The doubt of $n_\mathrm{g}$ is $\sqrt{n_\mathrm{g}}$. Divided by the time, the gross rate has the doubt $\sqrt{n_\mathrm{g}}/t_\mathrm{g}$.
2. In the same way the background rate has the doubt $\sqrt{n_\mathrm{b}}/t_\mathrm{b}$.
3. Square both, add them, and take the root:
$$ u(r) = \sqrt{\frac{n_\mathrm{g}}{t_\mathrm{g}^2} + \frac{n_\mathrm{b}}{t_\mathrm{b}^2}} . $$ {#eq:sur-net}

*What it says.* Taking something away makes the number smaller and its doubt larger.
:::

::: example ex:sur-thirty-minus-twenty (Thirty less twenty)
*The question.* In ten minutes there are 30 clicks with a sample and 20 without it. What does the sample give?

*The difference.* $30 - 20 = 10$ clicks in ten minutes.

*The doubt.* $\sqrt{30 + 20} = 7.1$. So the answer is $10 \pm 7$, or $1.0 \pm 0.7$ per minute.

*Look back.* The two counts have doubts of 18 and 22 percent. That did not look bad. The difference has a doubt of 71 percent, and it is hardly larger than nothing. Two honest numbers gave a poor one, since most of the 30 clicks were never about the sample.
:::

::: figure fig:sur-subtract {fig=p10-04-subtract-and-grow width=1}
Two counts and their difference, with the numbers of the example. The bar gets shorter and its doubt gets longer.
:::

You know this trap from the kitchen scales. Weigh a lorry with its driver, then without him, and you will not learn his weight. *When a small thing is the difference of two large ones, look at the doubts first and at the difference later.*

## How to share the time {#sec:sur-share-time}

You have two hours. The sample may lie in the counter for one part of them, and the empty holder for the rest. *How would you split them?* Many people give all the time to the sample, because the sample is what they came for. But then nothing is known of the background, and the net rate is worthless.

::: derivation der:sur-share (The best split) {lean="none: the lowest point of a sum of two fractions, shown by completing a square"}
*We need:* the rates $r_\mathrm{g}$ and $r_\mathrm{b}$, at least roughly, and the whole time $T = t_\mathrm{g} + t_\mathrm{b}$.

1. In @eq:sur-net put $n = r\,t$. Then $u^2 = r_\mathrm{g}/t_\mathrm{g} + r_\mathrm{b}/t_\mathrm{b}$.
2. Multiply by the whole time and open the brackets: $u^2\,T = r_\mathrm{g} + r_\mathrm{b} + r_\mathrm{g}\,\frac{t_\mathrm{b}}{t_\mathrm{g}} + r_\mathrm{b}\,\frac{t_\mathrm{g}}{t_\mathrm{b}}$.
3. Only the last two terms depend on the split. Their product is always $r_\mathrm{g} r_\mathrm{b}$. Two numbers with a fixed product have the smallest sum when they are equal.
4. Set them equal, and you get
$$ \frac{t_\mathrm{g}}{t_\mathrm{b}} = \sqrt{\frac{r_\mathrm{g}}{r_\mathrm{b}}} . $$ {#eq:sur-share}

*What it says.* Give the more active one more time, but only by the root.
:::

::: example ex:sur-share-the-time (Two hours)
*The question.* The sample gives 5 clicks per minute, and the background is 2 per minute. How do you share two hours, and what do you win against an hour for each?

*The best split.* With the sample there are $5 + 2 = 7$ per minute. The ratio is $\sqrt{7/2} = 1.87$ to 1. That is 78 minutes for the sample and 42 for the background. The doubt is $\sqrt{7/78 + 2/42} = 0.37$ per minute.

*An hour for each.* $\sqrt{7/60 + 2/60} = 0.39$. The result would be $5.00 \pm 0.39$ per minute.

*Look back.* The best split wins only four percent. So nobody has to stop at minute 78 with a watch in the hand. Bad is only an extreme split.
:::

::: figure fig:sur-share {fig=p10-04-how-to-share-an-hour width=1}
The doubt of the net rate when two hours are shared, for 7 clicks per minute with the sample and 2 without it. Computed with @eq:sur-net.
:::

The curve in @fig:sur-share is flat in the middle and steep at both ends. Many good choices in the laboratory look like this one. You need not find the best point, only stay away from the walls.

## A ring of guards {#sec:sur-guards}

There is a better way than a long wait: make the background smaller. In the forties Willard Libby wanted to date old wood with carbon-14. In living things each gram of carbon gives only 14 decays in a minute, and in old wood it is fewer. His bare counter clicked about 500 times in a minute without any sample.

He put it into a housing of iron, eight inches thick. This took the rays of the walls and the ground away, and about 100 clicks per minute were left. They were muons, and iron does not stop them. So Libby did not try to stop them. He let them tell on themselves. Around the counter he set a full ring of other counters. A muon that reaches the middle has to go through the ring first. Each time the ring clicked, the counter in the middle was switched off for about a thousandth of a second. What was left were 1 to 6 clicks per minute [@nobellibby1960].

::: figure fig:sur-ring {fig=p10-04-ring-of-guards width=1}
Libby's counter from the front, drawn from his description. A muon crosses the ring and the middle at the same time and is not counted. A decay in the sample clicks only in the middle.
:::

::: figure fig:sur-three-backgrounds {fig=p10-04-libby-three-backgrounds width=1}
The three backgrounds of Libby's counter, in clicks per minute. For the last one the bar shows 3, and the black line goes from 1 to 6.
:::

::: example ex:sur-libby (One percent)
*The question.* A counter holds five grams of carbon and gives 75 clicks per minute for new wood [@nobellibby1960]. For how long must the sample stay in it for a doubt of one percent, with each of the three backgrounds? Take the background as well known from long nights.

*The rule.* Only the sample's own count has a doubt. It is $\sqrt{r_\mathrm{g}/t}$, and it shall be $0.01\,r$. So $t = r_\mathrm{g}/(0.01\,r)^2$.

*New wood.* Bare: $575/0.5625 = 1022$ minutes, 17 hours. In iron: $175/0.5625 = 311$ minutes. With the ring and a background of 3: $78/0.5625 = 139$ minutes.

*Old wood.* After four half-lives only 4.7 clicks per minute are left. Now the same rule gives 160 days for the bare counter, 33 days in iron and 2.4 days with the ring.

*Look back.* For new wood the guards save some hours. For old wood they decide if there is a date at all. The weaker the sample, the more a low background is worth.
:::

That is why Chapter 7 can speak about wood from the last ice age. The method did not begin with a better clock. It began with a quieter room.

::: figure fig:sur-check-net {fig=p10-04-check-net-rate width=1}
For the check questions. Counts and times for two samples, invented.
:::

::: check chk:sur-minus-the-background
1. Compute the net rates of P and Q in @fig:sur-check-net with their doubts. Which of the two is surely more than nothing?
2. For P the background was counted for a much longer time. Was that a waste?
3. Why must the empty holder be in the counter when you measure the background?
4. A muon goes through the ring but misses the counter in the middle. What happens, and is a click lost?
:::
