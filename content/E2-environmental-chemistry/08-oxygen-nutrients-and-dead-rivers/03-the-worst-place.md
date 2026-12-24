---
title: The Worst Place
---

## A pipe and a river {#sec:bod-pipe}

A town has a pipe, and the pipe ends in the river. What does the river look like one step below the pipe?

Before we can say what happens down the stream, we need the water at the start. Two waters come together, and each brings its load. A load is a flow times a concentration, as in Chapter 1. The mixture has the sum of the loads in the sum of the waters.

::: example ex:bod-pipe (Waste meets river)
A pipe brings 1 m³ of waste water in each second, with an oxygen demand of 200 mg/L. The river brings 20 m³ in each second, with 2 mg/L. What is the demand of the mixture?

A guess first: the river is twenty times as large, so 200 becomes about 10.

The sum: 1 mg/L is 1 g in a cubic metre. The pipe brings $1 \times 200 = 200$ g/s, and the river brings $20 \times 2 = 40$ g/s. Together these are 240 g/s in 21 m³/s, and $240/21 = 11.4$ mg/L.

*What this means:* the mixture demands 11.4 mg/L, and at 20 °C clean water holds 9.1 mg/L. The river *owes* more oxygen than it has. If no new oxygen came in, it would end with none at all. It lives because the air lends.
:::

At the pipe itself the oxygen is still good. The microbes have only just met their food. They need days for it, and in these days the water flows on.

## Two hands on one level {#sec:bod-two-hands}

Now sit in a boat that drifts with the water. Around you is always the same water, and you have the instrument with you. Two hands work on the level of the oxygen (@fig:bod-two-hands).

The first hand *takes*. The microbes use oxygen as fast as the waste decays. The more waste there is, the more they take in a day: $k_\mathrm{d}L$.

The second hand *gives*. The air brings oxygen in through the surface. How much? That depends on what is missing. Water that is saturated takes nothing. The emptier it is, the more goes in. Let us call the missing part the *deficit*, $D$. It is the saturation minus what is there. Then the air gives $k_\mathrm{r}D$ in a day.

::: figure fig:bod-two-hands {fig=e2-08-two-hands-on-one-level width=1}
The level is the oxygen in the water. The tap at the top gives more when the level is low. The tap below takes less when the waste gets less. The broken line is the saturation. A drawing.
:::

Both $k_\mathrm{d}$ and $k_\mathrm{r}$ are shares per day. The first belongs to the waste and the warmth. The second belongs to the river: a shallow brook that jumps over stones has a large $k_\mathrm{r}$, and a deep slow river has a small one.

The two hands pull on the deficit in opposite ways:

$$ \text{change of } D \text{ in a day} = k_\mathrm{d}L - k_\mathrm{r}D. $$ {#eq:bod-balance}

Read it once in words. The lack grows by what the microbes take, and it shrinks by what the air gives. In 1925 two men wrote this line for the Ohio River, H. W. Streeter and Earle B. Phelps [@streeterphelps1925]. They had measured the river below Cincinnati and wanted to know what the towns did to it. All the rest of this section is in that one line.

## Walk down the river in half days {#sec:bod-walk}

You need no new mathematics to follow the water. You need a pencil and small steps. Take a river with a demand of $L_0 = 20$ mg/L below the pipe and a first deficit of 1 mg/L, with $k_\mathrm{d} = 0.3$ and $k_\mathrm{r} = 0.6$ per day. We made these numbers up, and they are of the size that Streeter and Phelps worked with. One step is half a day.

In the first half day the microbes take $0.5 \times 0.3 \times 20 = 3.0$ mg/L. The air gives $0.5 \times 0.6 \times 1 = 0.3$ mg/L. So the deficit goes from 1 to 3.7, and the demand from 20 to 17. Then the same again with the new numbers.

| Days | Demand $L$ | Taken in the next half day | Given in the next half day | Deficit $D$ | Oxygen left |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 20.0 | 3.0 | 0.3 | 1.0 | 8.1 |
| 0.5 | 17.0 | 2.6 | 1.1 | 3.7 | 5.4 |
| 1 | 14.5 | 2.2 | 1.5 | 5.1 | 4.0 |
| 1.5 | 12.3 | 1.8 | 1.7 | 5.8 | 3.3 |
| 2 | 10.4 | 1.6 | 1.8 | 5.9 | 3.2 |
| 2.5 | 8.9 | 1.3 | 1.7 | 5.7 | 3.4 |
| 3 | 7.5 | 1.1 | 1.6 | 5.3 | 3.8 |
| 4 | 5.4 | 0.8 | 1.3 | 4.3 | 4.7 |
| 6 | 2.8 | 0.4 | 0.8 | 2.6 | 6.5 |

All numbers are in mg/L, and the last column is for 20 °C. Between the last rows some steps are left out.

Look at the third and the fourth column. In the beginning much is taken and little is given, and the oxygen falls. After one and a half days the two are nearly the same. After two days the air gives more than the microbes take, and the river recovers. Nothing happened at this place. No pipe is there, and no town. It is only the place where the two hands are equally strong.

Steps of half a day are coarse. Within a step both hands change, and the table does not see it. With finer and finer steps you come to a formula:

::: law law:bod-sag (The oxygen sag) {lean="none: the solution of a differential equation, checked here by a walk in steps"}
In a river that flows on evenly after one pipe, the deficit after the time $t$ is
$$ D = \frac{k_\mathrm{d}L_0}{k_\mathrm{r}-k_\mathrm{d}}\left(\mathrm{e}^{-k_\mathrm{d}t} - \mathrm{e}^{-k_\mathrm{r}t}\right) + D_0\,\mathrm{e}^{-k_\mathrm{r}t}. $$ {#eq:bod-sag}
If $k_\mathrm{r}D_0 < k_\mathrm{d}L_0$, the oxygen falls at first and rises later, and there is one lowest point. If not, it rises from the start.
:::

The curve is called the [[oxygen-sag>|oxygen sag]]. An **oxygen sag** is the dip of the oxygen in a river below a source of waste. The formula has two parts. The bracket is what the waste does: something grows because waste decays, and it is taken away by the air. This is the second tub in the chain of Chapter 1 (@sec:wdg-two-tubs). The last part is the lack that the river had before, and the air makes it good.

::: figure fig:bod-sag {fig=e2-08-sag width=1}
The sag for the river of the table. Full line: the oxygen by the formula. Broken line: the oxygen demand that is left. Rings: the walk in steps of half a day. The coarse walk makes the lack too large by up to 0.8 mg/L. Computed.
:::

*When does it hold?* The formula knows one pipe, one speed and one warmth. It knows no light and no mud at the bottom. It also does not know that oxygen cannot be less than zero. If $D$ comes out larger than the saturation, the formula has left the real world. Then the oxygen is gone for a stretch of the river, and other microbes go on without it. What they use in its place is told in E6, Chapter 5.

## The worst place {#sec:bod-lowest}

Where is the lowest point? It is where the lack grows no more and shrinks not yet. There the two hands are equal:

$$ k_\mathrm{d}L = k_\mathrm{r}D. $$ {#eq:bod-equal}

Streeter and Phelps described it with nearly the same words. The curve has a distinct lowest point, where the two rates are equal for a moment. If you put @eq:bod-decay and @eq:bod-sag into this line and solve it, you get the time:

$$ t_\mathrm{low} = \frac{1}{k_\mathrm{r}-k_\mathrm{d}}\,\ln\!\left[\frac{k_\mathrm{r}}{k_\mathrm{d}}\left(1 - \frac{D_0\,(k_\mathrm{r}-k_\mathrm{d})}{k_\mathrm{d}L_0}\right)\right]. $$ {#eq:bod-lowest}

A problem at the end leads you through the steps (@exr:bod-lowest-time).

::: example ex:bod-sag (Two days below the town)
Take the river of the table: $L_0 = 20$, $D_0 = 1$ mg/L, $k_\mathrm{d} = 0.3$ and $k_\mathrm{r} = 0.6$ per day. When is the oxygen lowest, and how much is left at 20 °C?

A guess first: the table says about two days, and about 3 mg/L.

The sum: the inner bracket is $1 - 1 \times 0.3/(0.3 \times 20) = 0.95$. So $t_\mathrm{low} = \ln(2 \times 0.95)/0.3 = 0.642/0.3 = 2.1$ days. The demand that is left is $20\,\mathrm{e}^{-0.3 \times 2.14} = 10.5$ mg/L. With @eq:bod-equal the deficit is $0.3 \times 10.5/0.6 = 5.3$ mg/L. There are $9.1 - 5.3 = 3.8$ mg/L left.

*What this means:* the worst place is two days away from the pipe. If the river flows at half a metre in a second, these are 92 km. And nearly half of the waste is gone when the water is at its worst. The people who stand there see a sick river and no reason for it.
:::

::: figure fig:bod-river {fig=e2-08-river-with-the-curve width=1}
The same curve over the river. The town with the pipe is on the left, and the fish have their trouble at another town. The distances are for a river that flows half a metre in a second. A drawing with a computed curve.
:::

So the answer to the question of the first page is the third one. If you drew the lowest point at the pipe, you were in good company. We come back to it among the wrong ideas (@sec:bod-wrong-ideas).

What did the Ohio do? From June to the middle of October 1914 the water below Cincinnati had 5.7 parts per million of oxygen as a mean, which is about 5.7 mg/L. That was 68 percent of the saturation. The two authors computed that nearly three quarters of the oxygen that the river needed came out of the air on the way, and only a quarter was in the water from the beginning [@streeterphelps1925]. A river is not a tank with a store. It is a tank with a tap.

And here is a sag that nobody made with a pipe. In August 2022 a storm rained on a burning forest at the Klamath River in California. Mud from the burnt slopes went into the water. At a station 71 km below, the oxygen fell to zero for 5 hours, and it stayed below 5 mg/L for more than 16 hours. At the next station, 115 km further down, it fell from 7.4 to 6.7 mg/L only [@curtis2025]. On the way clean water from side streams had come in, and new air. Dead fish were found along 95 km. Food for microbes is what they get, and they do not ask where it is from.

## Change the river {#sec:bod-change}

Now play with it. Which change helps the river most: half of the waste, a faster river, or a cooler summer?

::: figure fig:bod-set {fig=e2-08-four-rivers width=1 interactive=set-the-river}
On the web you set the demand below the pipe, the new air and the temperature. The curve of the oxygen and its lowest point follow. In print you see four rivers: the one of @fig:bod-sag, and the same one with one change each. The dots are the lowest points. Computed; how the warmth changes the new air is our assumption.
:::

Some results, always with $D_0 = 1$ mg/L:

| What is changed | Lowest after | Oxygen left |
| --- | ---: | ---: |
| nothing | 2.1 days | 3.8 mg/L |
| half of the waste, $L_0 = 10$ | 2.0 days | 6.3 mg/L |
| half as much waste again, $L_0 = 30$ | 2.2 days | 1.3 mg/L |
| twice as much new air, $k_\mathrm{r} = 1.2$ | 1.4 days | 5.8 mg/L |
| a warm summer, 25 °C | 1.8 days | 2.6 mg/L |
| a cool autumn, 10 °C | 3.0 days | 6.7 mg/L |

Read the first two rows once more. Half of the waste does *not* leave you with twice the oxygen. It halves the deficit that comes from the waste. That is why people work with the deficit and not with the oxygen.

*The warmth in this table.* Three things change with it: the saturation, the decay and the new air. For the decay we took 4.7 percent faster for each degree, from the report of 1925. For the new air we assumed 2.4 percent for each degree. This number is an assumption of ours. The report of 1925 itself has a much larger one.

There is a second way to lose, and it is the weather. In a dry summer the river has less water, and the pipe has as much waste as before. The same waste then meets less water, and $L_0$ grows. Low water, warm water and long nights without wind come together in one week of the year. A treatment plant must be built for this week and not for the mean of the year.

## A second town {#sec:bod-second-town}

Two days below the first town there is a second one, and it has a pipe as well. Each town brings its river a demand of 10 mg/L. By itself each would be harmless.

::: figure fig:bod-two-pipes {fig=e2-08-two-pipes width=1}
Two towns on one river. Full line: both pipes. Broken line: the first town only. The second pipe is at 2 days, where the river is just at its first low. For $D_0 = 1$ mg/L and 20 °C. Computed; the river is invented.
:::

After the first pipe the oxygen falls to 6.3 mg/L. The second waste comes in before the river has recovered, and 3.7 days after the first pipe only 4.4 mg/L are left (@fig:bod-two-pipes). Whose fault is it?

The formula gives an answer that a court could use. It has no products of two loads in it, so the deficits add up. At the worst place the deficit is 4.7 mg/L. Of this 2.2 come from the first town, 2.4 from the second, and 0.1 is left of what the river lacked before. Each town can say with a good conscience: "Below *our* pipe the water is fine." Both are right, and the fish are dead between them. A river needs one account for all its towns. The commission that you will meet in @sec:bod-river-back was made for this.

::: check chk:bod-sag
@fig:bod-check-sag shows the oxygen below the same pipe in two rivers, 1 and 2.

1. Which river has the larger $k_\mathrm{r}$?
2. Which one is a deep and slow river, and which one is shallow and full of stones?
3. A friend says: "In river 1 the waste decays faster." The $k_\mathrm{d}$ is the same in both. What did he mistake for what?
:::

::: figure fig:bod-check-sag {fig=e2-08-check-sag width=1}
For @chk:bod-sag. Both rivers get the same waste. Computed for two invented rivers.
:::
