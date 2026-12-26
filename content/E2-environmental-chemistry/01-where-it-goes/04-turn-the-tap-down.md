---
title: Turn the Tap Down
---

## Half the source, and then you wait {#sec:wdg-tap-down}

A town decides to halve what its chimneys give off. It is done over night. What does the air do the next morning?

Take the account and go step by step. Before the change the store was 100 units, and the residence time was one day. So the source was 100 units a day, and as much was lost. Now the source is 50 units a day. We go in steps of a tenth of a day. In one step 5 units come in, and a tenth of the store leaves.

| Time in days | Store at the start | Comes in | Leaves | Store at the end |
| ---: | ---: | ---: | ---: | ---: |
| 0.0 | 100 | 5 | 10 | 95 |
| 0.1 | 95 | 5 | 9.5 | 90.5 |
| 0.2 | 90.5 | 5 | 9.05 | 86.5 |
| 0.3 | 86.5 | 5 | 8.65 | 82.8 |
| 0.4 | 82.8 | 5 | 8.28 | 79.5 |

Go on for a few lines yourself. The store falls, and each step is smaller than the one before. After one day it is 67.4, and after three days it is 52.1. It never falls below 50, because at 50 as much leaves as comes. The new steady state is *half of the old one*. A half of the source gives a half of the store, but not on the next morning (@fig:wdg-tap-turned-down).

::: figure fig:wdg-tap-turned-down {fig=e2-01-tap-turned-down width=1}
The source is halved at time zero. The store follows, fast at first and then more and more slowly, until it is half of the old one. The dots are our steps of a tenth of a day, and the line is the formula of this section. Computed for a residence time of one day.
:::

There is a formula for the curve. You do not need it to understand the chapter, but it saves you many lines of the table.

::: derivation der:wdg-approach (The way to the new steady state)
Look at the *distance* to the new steady state, $d = m - m_\infty$, and not at the store itself.

1. In a short time $\Delta t$ the store changes by $(S - m/\tau)\,\Delta t$. This is the law of the store.
2. In the new steady state $S = m_\infty/\tau$. Put it in: the change is $-(m - m_\infty)\,\Delta t/\tau = -d\,\Delta t/\tau$.
3. So in each short time the distance gets smaller by a fixed *share* of itself. This is the rule of a decay of first order, and you know its curve from P2: $d$ falls as $\mathrm{e}^{-t/\tau}$.
4. Write $m_0$ for the store at the beginning. Then
$$ m(t) = m_\infty + (m_0 - m_\infty)\,\mathrm{e}^{-t/\tau}. $$ {#eq:wdg-approach}
:::

::: lean der:wdg-approach
**A computer checked this.** Lean checked both directions, for each residence time above zero. A store that obeys the law of the store follows @eq:wdg-approach at each time from the start on, and a store on this curve obeys the law. So there is no second curve with the same start. That the change in a short time becomes a rate at one moment went in as it is, and so did the source and the residence time that do not change after the start.
:::

Test it with the table. After one day the formula gives $50 + 50 \times 0.368 = 68.4$, and our steps gave 67.4. The steps are a little too fast, because we let a tenth of the *old* store leave during the whole step. With steps of a hundredth of a day you get 68.3.

The formula works for a source that grows as well. Then $m_0$ is smaller than $m_\infty$, and the store climbs, fast at first and then more and more slowly.

::: figure fig:wdg-box-with-a-tap {fig=e2-01-box-with-a-tap width=1 interactive=box-with-a-tap}
A box with a tap. Set the source and the residence time, and wait. Which of the two decides *where* the curve ends, and which decides *how soon* it gets there? Computed from @eq:wdg-approach.
:::

Try two things with @fig:wdg-box-with-a-tap. Double the source and leave the time. Then double the time and leave the source. The end is the same in both cases, and the way to it is not.

## One, two, three residence times {#sec:wdg-what-is-left}

What if the source stops altogether? Then $m_\infty = 0$, and what is left is $\mathrm{e}^{-t/\tau}$ of the store. Three numbers are worth a place in your memory (@fig:wdg-what-is-left):

- after one residence time 37 percent are left;
- after two residence times 14 percent are left;
- after three residence times 5 percent are left.

::: figure fig:wdg-what-is-left {fig=e2-01-what-is-left width=1}
What is left after the source has stopped, against time in units of the residence time. The dashed line marks the half-life, at 0.69 of the residence time. Computed.
:::

So a residence time is *not* the time after which all is gone. It is also not the half-life. One half is gone after $t_{1/2} = 0.693\,\tau$, and this is earlier.

::: example ex:wdg-sulfate-stops (A region stops burning coal with sulfur)
The sulfate in the haze of a region has a residence time of 4 days. All its sources stop on one day. When is one tenth left?

We need $\mathrm{e}^{-t/\tau} = 0.1$. The natural logarithm of 10 is 2.303, so $t = 2.303\,\tau = 2.303 \times 4 = 9.2$ days.

*What this means:* less than ten days, about as long as a school holiday in autumn. Haze is the pollution that answers at once.
:::

::: example ex:wdg-cfc-stops (All the world stops with CFC-11)
CFC-11 is a gas with chlorine that harms the ozone layer. (Chapter 4 has its story.) It stays for 52 years [@wmo2022]. If nothing more came into the air from one day on, one half would be left after $0.693 \times 52 = 36$ years, and one tenth after $2.303 \times 52 = 120$ years.

*What this means:* a child who is born on this day can see the first half go. The last tenth is a matter for the grandchildren of this child.
:::

::: figure fig:wdg-three-stops {fig=e2-01-three-stops width=1}
Three substances after their source has stopped: sulfate, methane and CFC-11. The three curves are the same curve. Only the scale below them differs: days, years and decades. Computed with 4 days, 9.1 years and 52 years.
:::

@fig:wdg-three-stops shows the point of the whole chapter. There is one curve for all substances, and $\tau$ stretches it. If you know $\tau$, you know how long a mistake lasts, even before it is made.

::: example ex:wdg-one-factory (One small source that never stops)
In 2019 the world still gave off about 45 Gg of CFC-11 in the year, that is 45,000 tonnes [@wmo2022]. Is this much?

*In one year:* one mole has 137.4 g, so it is $3.28\times 10^{8}$ mol. Spread in $1.77\times 10^{20}$ mol of air it makes $1.85\times 10^{-12}$, which is 1.9 ppt.

*If it went on for ever:* the store would settle at $S\tau = 45 \times 52 = 2340$ Gg, and this is $1.85 \times 52 = 96$ ppt.

*What this means:* a gas that stays for 52 years piles up to 52 times the source of one year. The same 45,000 tonnes a year of a substance that stays for 4 days would pile up to about 500 tonnes. The source is the same. The stay decides what the source does.
:::

## Still rising {#sec:wdg-still-rising}

Now to the question of the first page. The source of a gas has grown for many years. From today on it stays the same. What does the store do?

It goes on rising. While the source grew, the loss ran behind it. The loss is a share of the store, and the store had not caught up. So today the source is still larger than the loss. As long as this is so, the store grows, and it does not matter that the source stopped growing. Only when the loss has reached the source does the store stand still (@fig:wdg-source-steady).

::: figure fig:wdg-source-steady {fig=e2-01-source-steady-store-grows width=1}
Above: the source, which grows for forty years and then stays. The broken line is the loss. Below: the store. Look at the year in which the source stops growing. The store does not notice it. Computed for a residence time of twenty years, with invented units.
:::

Did you draw it differently? Then you are in good company. John Sterman and Linda Booth Sweeney gave a question of this kind to graduate students of the Massachusetts Institute of Technology [@sterman2007]. It was about the greenhouse gases. Most of them believed that the amount in the air can be held steady while the emissions stay *above* what is taken out. The authors compare it with the belief that a tub will never overflow if it fills faster than it drains. These were people who could solve much harder equations. So it is no question of cleverness. The eye takes the shape of the one curve and gives it to the other.

*A better habit:* never ask "does the source go up or down?" first. Ask "is the source above or below the loss?"

::: check chk:wdg-still-rising
A gas has a residence time of 50 years. In 2030 its source is twice as large as its loss.

1. In 2031 the source falls by one tenth. Does the store rise or fall?
2. By which share must the source fall, so that the store stays as it is?
3. The source is cut by exactly this share and then held. Does the store ever come back to the smaller value that it had in the year 2000?
:::
