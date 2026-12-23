---
title: Twenty tea bags
---

**Not yet tested by a person.** We planned this lab on paper. Nobody has weighed the bags yet, and each mass that we print here is simulated.

## The question

A packet says "20 bags, 40 g". How heavy is one tea bag? How heavy will the next one be? And does the packet hold what it says? One afternoon with a scale answers all three, but each answer needs its own "±".

Write down your guess before you start: ten bags will tell me the mass of the next bag to within ______ g, because ______.

::: lab lab:rep-tea-bags (Twenty tea bags) {kind=home kit=kitchen,pharmacy,measuring materials="tea-bag 20 pieces, safety-glasses 2 pieces"}

You need a new packet of tea and about 40 minutes. A second person can read the display while you write.

::: safety

Read this first. The lab is dry and has no chemicals, but the scale and the small parts of a bag need care.

- **Wear:** Everybody at the table wears safety glasses in step 7, because fine dust flies up when a bag is torn open.
- **Your hands:** wash and dry them before you start, because somebody may drink this tea later.
- **The scale:** take one that runs on a battery, and keep the table dry.
- **The battery:** many scales run on a button cell, and a child who swallows one needs a hospital at once [@poisoncontrolbattery2026]. No child under six years is in the room. The lid of the battery stays closed. After the lab the scale goes where no small child can reach it.
- **The bags:** some have a thread, and some are closed with a small metal staple. The staple is sharp, and a small child can swallow it. Count the staples against the number of bags that you opened, put them into the waste at once, and wipe the table.
- **Throw away:** a bag may be used as tea only if it lay on a clean sheet of paper each time, on a kitchen scale with a clean pan, and was not opened. All others go into the waste bin, together with the loose tea and the empty paper. Nobody can know what the pan has touched before.
- **If something goes wrong:** when somebody has swallowed a battery or a staple, call the emergency number of your country at once. Do not make the person vomit. Write it here before you start: ______

:::

**On the table.** The closed packet. A scale with a step of 0.01 g, or of 0.1 g. A sheet of clean paper that is a little smaller than the pan, and a second one for the bags that are done. A bowl for the loose tea. A scale that shows only whole grams does not work here, since it gives 2 g for nearly every bag.

@fig:rep-lab-scales shows the three kinds of weighing.

1. Switch the scale on and wait five minutes. Put the sheet on the pan and set the display to zero.
2. Open the packet. Dry tea takes up moisture from the air, so do all the weighings in one go. If each bag has a wrapper of its own, leave it on.
3. Lay the bags on the sheet one by one, and write down each display with all its digits. Look at the zero before each bag. **Stop after ten.**
4. Do the first part of the analysis now. You need the range before you see the next bag.
5. Weigh the other ten bags one by one.
6. Lay all 20 bags on the pan together and read once.
7. Put on the safety glasses. Tear five bags open low over the bowl, so that the dust stays in it, and shake the tea out. Weigh the five empty bags together, with their threads, tags, staples and wrappers.

::: figure fig:rep-lab-scales {fig=f3-07-lab-scales width=1}
The three kinds of weighing: one bag, all twenty bags, and five empty ones. A clean sheet of paper lies on the pan each time. The displays are simulated.
:::

:::

## What you see, what the crowd does, what the symbols say

**You see:** twenty numbers that begin with the same digit and differ in the second one. No bag is "the" tea bag.

**The crowd:** think of the thousands of bags that the machine filled that day. Your twenty are a small handful of them. The mean of a handful moves little from one handful to the next. A single bag moves as much as it always did.

**The symbols:** the mean has $u = s/\sqrt{N}$, and one more bag has the scatter $s$ of its own on top. The squares add, as in @sec:rep-what-95-promises:
$$ \bar{x} \pm t_{95}\,\frac{s}{\sqrt{N}} \quad \text{for the mean}, \qquad \bar{x} \pm t_{95}\,s\,\sqrt{1 + \frac{1}{N}} \quad \text{for one more bag.} $$ {#eq:rep-one-more}
More bags make the first range as narrow as you like. The second one stops shrinking near $\pm\,1.96\,\sigma$, the scatter of the bags themselves (@fig:rep-one-more).

::: figure fig:rep-one-more {fig=f3-07-one-more width=0.85}
Half the width of the two ranges against the number of bags, both in units of $s$. After ten bags there is little more to gain for the next bag. For the mean there still is.
:::

## The analysis

1. **After ten bags.** Compute $\bar{x}$ and $s$, and with $t_{95} = 2.26$ the range for one more bag. Write it down. Now weigh the other ten. How many of them lie in the range? In a long series of such labs it would be 9.5 of 10 on average, and about one lab in three finds at least one bag outside.
2. **All twenty.** Compute $\bar{x}$, $s$ and $u$ again, and both ranges with $t_{95} = 2.09$. Draw your twenty bags as dots and the two ranges above them, as in @fig:rep-lab-tea-bags. Which of the ranges has become narrower since bag number ten?
3. **The sum.** Add your twenty displays and compare with the one weighing of all the bags. Each display was rounded to the step $d$ of the scale, so the sum has $u = \sqrt{20} \times d/\sqrt{12} = 1.3\,d$. If the gap is several times larger, the scale treats light things in another way than heavy ones.
4. **The packet.** The 40 g on a packet are meant for the tea without its paper. Take four times the mass of your five empty bags from the mass of all twenty. Is there as much tea as the packet says?
5. **Two sentences.** Write the result once for a neighbour who buys this tea, and once for a chemist who will go on computing with it. Both sentences have to be true, and neither may have a "±" without its meaning. Check them against the five parts of @fig:rep-sentence.

::: figure fig:rep-lab-tea-bags {fig=f3-07-lab-tea-bags width=0.9}
Our simulated bags. The first ten are the hollow dots. The violet bar is the range that they foretell for one more bag, and one of the next ten falls outside. The brown bar is the range for the mean of all twenty.
:::

| | Simulated | Yours |
| ----------------------------- | ------- | ------- |
| Mean of ten bags, g | 2.347 | |
| $s$ of ten bags, g | 0.058 | |
| Range for one more, from ten, g | 2.21 to 2.49 | |
| How many of the next ten inside | 9 | |
| Mean of twenty, g | 2.364 | |
| $s$ of twenty, g | 0.079 | |
| $u$ of the mean, g | 0.018 | |
| Range for the mean, g | 2.33 to 2.40 | |
| Range for one more, from twenty, g | 2.20 to 2.53 | |
| Sum of the displays, and all at once, g | 47.27 and 47.26 | |
| Five empty bags, g | 1.54 | |
| Tea in the packet, g | 41.1 | |

The last line needs a second look, and @fig:rep-lab-what-the-packet-holds has its parts.

::: figure fig:rep-lab-what-the-packet-holds {fig=f3-07-lab-what-the-packet-holds width=0.85}
The one weighing of all twenty bags, cut into its parts. The paper is four times the mass of the five empty bags, $4 \times 1.54 = 6.16$ g. The tea is what remains, and it is a little more than the 40 g on the packet. Simulated.
:::

Read our two sentences only after you have written yours.

- *For the neighbour:* "A bag of this tea has about 2.4 g with its paper, and nearly every bag lies between 2.2 and 2.5 g."
- *For the chemist:* "The mean mass of a bag with paper, thread and tag is 2.364(18) g; the bracket is the standard uncertainty from the scatter of 20 bags of one packet, and the error of the scale is not in it."

The first one uses the range for one more bag, because the neighbour will hold one bag and not the mean. It rounds more, since nobody at the shelf needs the third digit.

## It did not work?

These are the causes that we expect, because nobody has sent us a result yet.

- **The display stays at zero for one bag.** Many scales take a light thing for a drift of their zero and hide it. Put a cup on the sheet and do not press zero. Read with and without the bag, and take the difference.
- **All bags have nearly the same mass.** With a step of 0.1 g you may see only two or three different numbers. Then $s$ comes mostly from the rounding. Weigh the bags in pairs, and say so in your report.
- **The masses climb from bag to bag.** The zero drifts, or the tea takes up moisture. Weigh the first bag once more at the end.
- **One bag is far off.** Look at it. A torn bag or a doubled thread is a reason to leave it out, and you write that down. A strange number is no reason by itself, and Chapter 10 tells what to do with it.

## Change one thing

- Foretell the range for one more bag of *another* packet of the same tea. Then weigh one. Why may your range fail here more often than it promises?
- Do the first part with four bags and not ten. How much wider is the range, and which part of that comes from $t_{95}$?
