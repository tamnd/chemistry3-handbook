---
title: Solutions
---

## Check yourself

::: answer chk:a-gap-and-its-uncertainty
1. The gap is 0.09 g. Its uncertainty is $\sqrt{0.03^2 + 0.04^2} = 0.05$ g. So the gap is 1.8 uncertainties wide, and scatter could have made it.
2. By $\sqrt{2}$, or 1.41. The two squares are equal, so their sum is twice as large.
3. The uncertainties of the two means, or the scatter and the number of readings in each group. Percent does not decide.
4. Hardly anything. The part from the air falls from 0.05 mg to 0.03 mg, but the 0.49 mg from the compounds stays. The $u$ of the gap is still 0.49 mg.
:::

::: answer chk:shuffle-the-labels
1. In 20 ways: $6 \cdot 5 \cdot 4/(3 \cdot 2 \cdot 1)$. The best split is one of them, and the opposite split has the same size. So $P$ is at least 2 in 20, or 0.10.
2. All hands of one heap have the same number of true fillings from the air. Each of these cards is about 0.01 g heavier than the others, and one more of them in the hand moves the gap by about 0.003 g.
3. The word "if". The count starts with labels that make no difference. It cannot say how likely that start is.
4. The day. Another worker, a warmer room or a new solution on Tuesday moves all five results of the second flour. The count sees only that the label matters, and the label is "flour and day". It would have been better to analyse some of both flours on each day.
:::

::: answer chk:a-brewer-with-few-readings
1. Here $\nu = 3 + 3 = 6$. In this row 2.6 lies between 2.45 and 3.14, so $P$ is between 0.05 and 0.02.
2. There are two means, one for each group. In each group the five distances add up to zero, so one of them is not free.
3. With $\nu = 4$ the limit for 0.05 is 2.78. So 2.5 is below it, and $P$ is between 0.10 and 0.05.
4. It takes for granted that the readings come from a bell. So it also knows how rare it is that two groups of three lie far apart while each is tight. The cards see only the order and the sums.
:::

::: answer chk:two-groups
1. The means are 5.140 and 5.230 g/L, so the gap is 0.090 g/L. Both groups have $s = 0.0316$, so $u = \sqrt{0.0316^2/4 + 0.0316^2/4} = 0.022$ g/L and $t = 4.0$. In the row for 6 this is between 3.71 and 5.21, and $P$ is between 0.01 and 0.002.
2. $0.090 \pm 2.45 \cdot 0.022$, or from 0.035 to 0.145 g/L with 95 percent.
3. Nearly 8. All the doubt comes from the nine readings, and they have eight free distances.
4. Below. Zero is outside the range, so $t$ is larger than the limit for 0.05.
:::

::: answer chk:pairs
1. Eight pairs. Each coin is on both balances, so its mass drops out of the difference. There are eight differences with one mean, and $\nu = 7$.
2. The mean is 0.40 mg, $s = 0.179$ mg, $u = 0.179/\sqrt{6} = 0.073$ mg and $t = 5.5$. In the row for 5 this lies between 4.03 and 5.89, so $P$ is between 0.01 and 0.002.
3. Six coins that all show the same side: $2/2^6 = 1/32$, or 0.03. The count of signs forgets how large the differences are, so it is less sharp here.
4. That the pairs differ from each other as much as one measurement scatters: $s_p^2 + s_e^2 = 2 s_e^2$, so $s_p = s_e$. Two groups of $N$ have $u^2 = 4 s_e^2/N$, and $N$ pairs have $u^2 = 2 s_e^2/N$. The pairing has made $u$ smaller by a factor of 1.4, as twice the readings would do. It gains nothing when $s_p = 0$, and then the differences scatter 1.4 times as much as each list.
:::

::: answer chk:what-the-chance-does-not-say
1. If there were no difference, a gap at least as large as this one would come up in 2 of 100 experiments. How often a repetition succeeds depends on the real gap and on the number of readings, and $P$ does not know them.
2. That the test cannot decide. The range holds zero, and it also holds 5 mg/L. So the filter may do nothing, or it may be a great success. Report the gap with its range, and take more readings.
3. $14 \cdot 0.80 = 11.2$ real hits and $6 \cdot 0.05 = 0.3$ false ones. About 11 or 12 hits, and most likely none of them is false.
4. $0.05/10 = 0.005$ for each metal. The $P$ of 0.03 is above it.
:::

::: answer chk:how-many-readings
1. $16 \cdot (0.3/0.2)^2 = 36$, and one more for the $t$, so 37 in each group.
2. It falls to a quarter.
3. That she tested twice, after 8 and after 12 readings, and what both tests gave. With two looks the limit of 0.05 raises more than 5 false alarms in 100. The best next step is a new experiment with an $N$ that is fixed before it.
4. The rivers in (a) are two groups with partners, for each river is its own partner: eight differences and $\nu = 7$. The tablets in (b) are one mean and a known value, with $\nu = 11$. In (c) there are three groups, so wait for Chapter 11.
:::

## Problems

::: answer exr:two-titres
The gap is 0.11 mL with $u = 0.039$ mL, $t = 2.8$ and $\nu = 5.8$. $P$ is between 0.05 and 0.02, and the range goes from 0.01 to 0.21 mL.
:::

::: solution exr:two-titres
The two pieces are $0.05/\sqrt{4} = 0.025$ and $0.06/\sqrt{4} = 0.030$ mL, and $u = \sqrt{0.025^2 + 0.030^2} = 0.039$ mL. So $t = 0.11/0.039 = 2.8$. @eq:two-welch gives $\nu = 5.8$, and we take the row for 5. There 2.8 lies between 2.57 and 3.36. A computer finds $P = 0.03$. The range is $0.11 \pm 2.57 \cdot 0.039$ mL. The two people probably do not see the end point at the same moment, but the gap could be tiny or 0.2 mL. It says nothing about who is right.
:::

::: answer exr:two-read-ranges
The first sentence is (b), the second (c), the third (d) and the fourth (a). $P$ is below 0.05 in (b) and (c).
:::

::: solution exr:two-read-ranges
$P$ is below 0.05 when zero is outside the range. This is all that $P$ tells you, and it puts (b) with (c) and (a) with (d). For the sentences you need the grey zone too. In (b) the whole range is beyond it, and in (c) and (d) the whole range is inside. In (a) the range reaches from one side across the zone to the other. Small gaps and large ones of both signs are possible, so this study needs more samples.
:::

::: answer exr:two-crowds
(d) has 0.5 and (b) has 8.1. The pictures (a) and (c) both have $t = 2.6$.
:::

::: solution exr:two-crowds
In (a) the gap is 18 and in (c) it is 6, so it is three times as large. But the scatter is three times as large too. $t$ is the gap divided by its uncertainty, and the factor 3 drops out. So $t$ tells you how well a gap stands out from the scatter, and not how large it is. For the size you need the gap itself, with its unit.
:::

::: answer exr:two-pair-or-not
1. Pairs, $\nu = 11$.
2. Two groups, $\nu$ up to 12.
3. Pairs, $\nu = 6$.
4. Two groups, $\nu$ up to 18.
:::

::: solution exr:two-pair-or-not
The halves of an apple share the apple, and the two analyses of a batch share the batch. The tablets share nothing, and the numbers 6 and 8 already show that there can be no partners. In the last plan the partners are made up. Flask 3 of the one list has nothing in common with flask 3 of the other. Sorting makes the differences look nearly equal, so their scatter is much too small, and $t$ is much too large. A pair must exist before the readings.
:::

::: answer exr:two-five-readings
There are ten ways. Three of them give a gap of 2.33 mg/L or more to one side or the other, so $P = 0.3$. No result of this study can have a $P$ below 0.1.
:::

::: solution exr:two-five-readings
The five numbers add up to 27. If the group of two has the sum $S$, the gap is $(27 - S)/3 - S/2$. The ten gaps are $-3.50$, $-1.83$, $-1.00$ twice, $-0.17$ twice, 0.67, 1.50, 2.33 and 3.17. The real one is 2.33. The ways with 3.17, 2.33 and $-3.50$ are at least as far from zero. The curve gives $t = 1.5$ and $P = 0.23$, which is not far away. With ten ways, one of them is 0.1. So this study could not have shown anything, whatever the river does, and one could have known it before the first sample.
:::

::: answer exr:two-gas-from-gas
The gap is 1.4 mg with $u = 0.9$ mg, $t = 1.5$ and $\nu = 3.3$. $P$ is above 0.10, and the range goes from $-1.6$ to $+4.4$ mg. Six fillings cannot decide it.
:::

::: solution exr:two-gas-from-gas
Nitric oxide gives the mean 2.30008 g with $s = 1.82$ mg, and ammonium nitrite 2.29869 g with $s = 0.28$ mg. $u = \sqrt{1.82^2/4 + 0.28^2/2} = 0.93$ mg. Nearly all the doubt comes from the four fillings with nitric oxide, so $\nu$ is close to 3, and the limit is 3.18. A gap of 1.4 mg would be interesting, because a rest of oxide in the gas makes it heavier. More fillings help little while they scatter by 1.8 mg. The better way is to find out why this source scatters so much, for example by leading the gas over the hot iron for a second time.
:::

::: answer exr:two-two-verdicts
Drug 1 has $t = 1.3$ and $P = 0.2$, and drug 2 has $t = 3.7$ and $P = 0.005$. The reason is not good. Only a test of the difference compares the two drugs.
:::

::: solution exr:two-two-verdicts
For drug 1, $u = 1.79/\sqrt{10} = 0.57$ h and $t = 0.75/0.57 = 1.3$. For drug 2, $u = 0.63$ h and $t = 2.33/0.63 = 3.7$. The two ranges are $-0.5$ to 2.0 h and 0.9 to 3.8 h, and they overlap. A small $P$ beside a large one is not a small $P$ for the gap between them. Two drugs with the same effect can easily give 0.04 and 0.20. Here the difference is well shown, but by the ten pairs of @ex:two-student and by nothing else.
:::

::: answer exr:two-iron-methods
As pairs: $0.30 \pm 0.045$ mg/L, $t = 6.7$ with $\nu = 4$, and $P$ between 0.01 and 0.002. As groups: the same gap with $u = 1.58$ mg/L, $t = 0.2$ and $P = 0.85$.
:::

::: solution exr:two-iron-methods
The differences are 0.3, 0.2, 0.4, 0.2 and 0.4 mg/L, with $s = 0.10$ and $u = 0.10/\sqrt{5} = 0.045$ mg/L. The samples have between 2 and 9 mg/L, and in the two lists this spread of 2.5 mg/L is all that one can see. In the words of the derivation, $s_p$ is 2.5 and $s_e$ is $0.10/\sqrt{2} = 0.07$ mg/L. The difference takes the sample out. The new method gives more iron in each of the five samples. Which of the two methods is right is another question, and a sample with a known amount can answer it.
:::

::: answer exr:two-little-argon
1 percent makes the globe heavier by 9.8 mg, and 0.01 percent by 0.098 mg. For the smaller share he would need about 34 fillings of each kind.
:::

::: solution exr:two-little-argon
A particle of argon has 39.95 and one of nitrogen 28.01 units of mass. If one particle in 100 is exchanged, the mass grows by $0.01 \cdot (39.95 - 28.01)/28.01 = 0.43$ percent of 2.30 g, which is 9.8 mg. For 0.01 percent it is a hundred times less. The gap is then $0.098/0.14 = 0.7$ of the scatter, and @eq:two-plan gives $16/0.7^2 = 33$, and one more for the $t$. This is only the scatter. A shared push of 0.1 mg, from the filling or from the balance, would look the same, and no number of fillings removes it.
:::

::: answer exr:two-highly-significant
It showed that the gap is hardly chance. The range of the gap is missing. Ask if 0.02 matters to anything in the river, and what else differs between the two places.
:::

::: solution exr:two-highly-significant
With 3000 readings even a tiny gap has a small $P$. A pH that is higher by 0.02 means about 5 percent less $\mathrm{H^+}$. So ask first if this matters to a fish or to a pipe. Then ask about a shared push. Were the two places read with the same electrode, at the same hour and at the same temperature? An electrode that is wrong by 0.02 gives this gap in all 3000 readings, and $P$ does not see it. "Significant" is not "important", and it does not name a cause either.
:::

::: answer exr:two-tea-bags
About 34 bags of one machine. For two machines about 65 of each, so 130 in all.
:::

::: solution exr:two-tea-bags
2 percent of 2.00 g is 0.04 g, so the scatter is twice the gap. One list against a known value has $u = s/\sqrt{N}$, as the pairs have, and @eq:two-plan-pairs gives $8 \cdot 2^2 = 32$. Add two for the $t$. For two machines $16 \cdot 2^2 = 64$, and one more. The 2.00 g on the plan has no scatter, but a second machine has. This doubles $u^2$, so each group must be twice as large, and there are two groups.
:::

::: answer exr:two-four-metals
19 percent for the four metals. Five kinds of bottles make ten pairs, and then it is 40 percent. A safe limit for four tests is 0.0125.
:::

::: solution exr:two-four-metals
One test stays quiet with the chance 0.95, and four stay quiet with $0.95^4 = 0.81$. For ten pairs it is $0.95^{10} = 0.60$. (The ten pairs are not separate, for each kind of bottle is in four of them, so the 40 percent is only a rough number.) The safe limit is $0.05/4$. And say in the report that there were four metals, also if only one of them showed a gap. For the five kinds, wait for the one test of Chapter 11.
:::

::: answer exr:two-price-of-a-pair
Pairs cost degrees of freedom, $N - 1$ against $2N - 2$. The range is 20 percent longer for $N = 5$ and 3 percent longer for $N = 20$. When you are not sure, take pairs.
:::

::: solution exr:two-price-of-a-pair
With $s_p = 0$ each list has the scatter $s_e$, and the groups give $u = \sqrt{s_e^2/N + s_e^2/N} = s_e\sqrt{2/N}$. The differences have $s_\mathrm{diff} = \sqrt{2}\,s_e$ by @eq:two-pairs, and $u = \sqrt{2}\,s_e/\sqrt{N}$ is the same. What differs is $t_{95}$: $2.78/2.31 = 1.20$ and $2.09/2.02 = 1.03$. This is a small price. If the partners do share something large, groups can cost you a factor of 35, as in @exr:two-iron-methods. So pairs are cheap insurance, except with only three or four of them.
:::

::: answer exr:two-milk-thirds
The three parts have $t = 2.0$, 0.5 and $-1.7$, and no $P$ is below 0.05. But the first part against the last has a gap of 0.070 with $u = 0.028$, $t = 2.5$ and $P = 0.02$. The slant is likely, and it needs a new set of samples to be sure.
:::

::: hint exr:two-milk-thirds
Each part is a list of differences, so $u = s/\sqrt{15}$ and $\nu = 14$, with the limit 2.14. Two parts are two groups of differences, and @eq:two-gap-uncertainty holds for them. Again the verdicts of single parts say nothing about the gap between the parts, as in @exr:two-two-verdicts. For the colleague: count how many other tests you would have made if the picture had looked different. Each of them is a silent test. The clean way is to use these 45 samples to find the question, and 45 new ones to answer it.
:::

::: answer exr:two-two-studies
They do not. The two gains differ by $0.4 \pm 1.3$ percent, so $t = 0.3$ and $P = 0.77$. Together they give $1.8 \pm 0.7$ percent, with $P = 0.006$.
:::

::: hint exr:two-two-studies
Compare the two gains with each other, and not each with zero. The uncertainty of their difference is $\sqrt{0.9^2 + 1.0^2}$. To put them together, give each the weight $1/u^2$, as in Chapter 9 (@eq:fit-weights). The new uncertainty is $1/\sqrt{1/0.9^2 + 1/1.0^2}$. "Not confirmed" was a verdict about zero. The second study found nearly the same number as the first, and it made the case stronger.
:::

::: answer exr:two-smallest-p
From $N = 4$ on: $2/70 = 0.03$. For $N = 3$ it is $2/20 = 0.1$. For $N$ pairs it is $2/2^N$, and this is below 0.05 from six pairs on.
:::

::: hint exr:two-smallest-p
How many ways are there to choose $N$ of $2N$ cards? The most extreme result has all large readings in one group, and its mirror image is as extreme. So at least two ways count. Your friend with three readings cannot get below 0.1, however large the gap is. The curve can go lower, because it takes one more thing for granted: that the readings come from a bell. With three readings nobody can test that. So the small $P$ would come from the bell and not from the readings.
:::

::: answer exr:two-push-of-the-air
The globe holds 1.84 L. The push is about 2.2 g, or 200 times the gap. When the barometer falls by 10 hPa, the push gets smaller by 22 mg, twice the gap. A second closed globe of the same size on the other pan feels the same push.
:::

::: hint exr:two-push-of-the-air
One litre of air has a mass of about 1.2 g. The push goes with the pressure, so it changes by 1 percent. The weather is a shared push that differs from day to day. If the weighings of one gas were all made in fine weather and those of the other in rain, the gap would be the weather. With a second globe on the other pan the push stands on both sides of the balance and drops out. This is a paired comparison, with glass for partners.
:::

::: answer exr:two-hundred-dollars
One analysis of each of 11 packets: $u = 0.0043$ percent, and the range is $\pm 0.0095$ percent. With two analyses there are 7 packets and the range is $\pm 0.011$, and with three there are 5 packets and $\pm 0.014$.
:::

::: hint exr:two-hundred-dollars
The mean has $u^2 = s_\text{packet}^2/N + s_\text{analysis}^2/(mN)$, with $N$ packets and $m$ analyses of each. What you compare with the limit is one list of $N$ means, so $\nu = N - 1$, and $t_{95}$ is 2.23, 2.45 and 2.78. The second analysis of a packet tells you nothing new about the other packets. It meets the same packet with the same error. If you say $N = 14$, you treat the packets as if they did not differ. Repeat the step that scatters, and that is the whole way from the shop.
:::
