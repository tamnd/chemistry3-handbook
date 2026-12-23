---
title: How many beans tell the mean?
---

**Not yet tested by a person.** We planned this lab on paper. The numbers that we print here are simulated.

## The question

You have a bag with two sorts of beans, 60 small ones and 40 large ones. You can compute the mean mass of a bean, as you did for chlorine. But a real sample never has *exactly* 60 and 40. If you take five beans without a look, how near is their mean to the computed one? And how many beans do you need until the two agree?

Write down a guess: with 5 beans I shall be wrong by about ______ percent, and with 40 beans by about ______ percent.

@fig:iso-lab-beans shows what is on the table.

::: figure fig:iso-lab-beans {fig=s13-04-lab-beans width=1}
Two heaps, a pocket scale with a lid as a pan, and a paper bag for the mixture. A drawing, because nobody has done the lab yet.
:::

::: lab lab:iso-beans (How many beans?) {kind=home kit=kitchen,measuring materials="dry-beans 50 g, paper-bag 1 piece, pocket-scale 1 piece"}

You need a helper, a pocket scale with a step of 0.01 g, and about 45 minutes. Take two sorts of dry beans that differ much in size, for example mung beans and soybeans. Take no kidney beans, because they are poisonous when they are raw.

::: safety

Read this first. The danger here is small things in small hands.

- **The beans:** a bean can stick in the throat of a small child. So do the lab where no child under six years is in the room. No bean goes into the mouth, the nose or the ear. Count the beans before and after the lab. All 100 must be there again, because a small child finds the one on the floor. Nobody eats the beans, and nobody cooks them later.
- **Allergy:** a person with an allergy to soy or to other beans does not touch them. Then do the lab on paper with our numbers.
- **The scale:** small scales often have a button battery. One that sticks in the throat of a child does severe damage within two hours [@poisoncontrolbattery2026]. The lid of the battery stays closed. After the lab the scale goes where no small child can reach it.
- **The bag:** take paper and no plastic bag, because a small child can pull a plastic bag over the head.
- **Eyes and hands:** safety glasses are not needed, because nothing splashes or flies. Keep the beans dry. Wash your hands at the end.
- **Throw away:** all beans go into the waste bin, and the bag goes to the waste paper.
- **If something goes wrong:** when somebody cannot breathe, has a bean stuck in the throat, or may have swallowed a battery, call the emergency number of your country at once. Do not make the person vomit. Write the number here before you start: ______

:::

**Part 1: the two "isotopes".**

1. Count 60 small beans and 40 large ones into two heaps.
2. Lay a light lid on the scale and set the display to zero.
3. Weigh 20 small beans together. Divide by 20. This is $m_1$.
4. Do the same with 20 large beans. This is $m_2$.
5. Compute the mean of the bag: $\overline{m} = 0.60\,m_1 + 0.40\,m_2$. Write it down before you go on.

**Part 2: the draws.**

6. Pour both heaps into the paper bag, close it and shake it.
7. Your helper looks away and takes 5 beans. Weigh them, divide by 5, and write down the mean.
8. Put them back, shake the bag, and do it twice more.
9. Do the same with 10, with 20 and with 40 beans.
10. Draw a graph as in @fig:iso-lab-beans-table: the number of beans along the bottom, the mean upward, and a line at your computed mean.
11. Count all beans. Are there 100?

:::

## A simulated run

A program has played the lab with invented beans of about 60 mg and 200 mg. Twenty small ones had 1.22 g and twenty large ones 4.08 g. So $m_1$ is 0.061 g, $m_2$ is 0.204 g, and
$$ \overline{m} = \qty{0.60}{} \times \qty{0.061}{g} + \qty{0.40}{} \times \qty{0.204}{g} = \qty{0.118}{g}. $$
That is 118 mg.

| Beans in a draw | Simulated means, mg | Largest error | Your means, mg | Your largest error |
| ---: | :---: | ---: | --- | --- |
| 5 | 90, 86, 140 | 32 mg | | |
| 10 | 118, 113, 99 | 19 mg | | |
| 20 | 113, 114, 122 | 5 mg | | |
| 40 | 119, 102, 118 | 16 mg | | |

::: figure fig:iso-lab-beans-table {fig=s13-04-lab-beans-table width=1}
The simulated means. The dots come nearer to the line when a draw has more beans, but chance still plays with them.
:::

**What you see.** Heaps of beans, and numbers that jump.

**What the crowd does.** In a draw of five beans there are 2 large ones in the mean, but often 1 or 3. Each large bean too many lifts the mean by about 29 mg. In a draw of 40 one bean too many lifts it by only 4 mg.

**What the symbols say.** @eq:iso-weighted-mean gives the mean of a huge crowd. For a small sample it is only the most likely neighbourhood.

A useful rule comes from the statistics of such draws. Four times as many beans make the usual error half as large, if you draw from a big heap. In the run above one draw of 40 was still off by 16 mg. That happens. Do not throw such a number away.

Now think of chlorine. The smallest crystal of table salt that you can see has more than a million million atoms of chlorine. No wonder that the wall can print 35.45.

## It did not work?

These are the causes that we expect, because nobody has sent us a result yet.

- **All draws lie on one side of the line.** The helper takes large beans more easily. Shake the bag, and take the beans from different places in it.
- **The scale shows nothing for five beans.** Its step is too coarse. Weigh with the lid on the pan, or begin with 10 beans.
- **The error does not get smaller.** Three draws are few. Do three more of each size, or put your results together with those of a friend.

## Change one thing

- Take 20 large beans and 80 small ones. Compute the mean first. Does the foot of the seesaw move as you expect?
- Let a friend mix a bag with a secret share. Weigh 40 beans. Can you say the share by the way of @sec:iso-road? How wrong are you?
- Would the lab be easier or harder with beans of 35 mg and 37 mg? Think of chlorine, and of the step of your scale.
