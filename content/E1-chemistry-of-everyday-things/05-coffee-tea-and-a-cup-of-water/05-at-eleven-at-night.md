---
title: At eleven at night
---

The two friends drank the same cup at four in the afternoon. Now it is eleven. One sleeps, and the other one lies awake and counts. Let us count with her. She has had one filter coffee of 200 mL, about 90 mg of caffeine. How much of it is still in her?

## Half goes, then half of the half {#sec:tea-half}

The liver takes caffeine out of the blood and changes it. You could think that it clears the same number of milligrams each hour, as a pump empties a cellar. It does not work like this. It takes the same *share* in each hour. When there is much, much goes. When there is little, little goes.

::: law law:tea-halves (The same time for each half) {evidence=xp:tea-dose lean="none: an empirical law for the body; the numbers are measured half-lives"}
For the amounts of caffeine in a normal day, the time in which half of it goes is the same from every starting amount. After $k$ half-lives, $\left(\tfrac{1}{2}\right)^k$ of the start is left.
:::

::: experiment xp:tea-dose (Does a larger dose take longer?)
In a collection of the data of 141 papers, researchers compared people who had been given small and large doses of caffeine. They found no clear effect of the dose on the half-life [@grzegorzewski2022]. If the liver worked like a pump with a fixed number of milligrams each hour, twice the dose would take twice as long, and this would show at once.
:::

A review gives a half-life of about 4 to 5 hours for healthy adults, and we compute with 5 hours [@struniewicz2025]. @fig:tea-half shows her cup.

::: figure fig:tea-half {fig=e1-05-half-and-half-again width=1}
A cup with 90 mg and a half-life of 5 h. Each step of 5 h leaves half of what was there before. The curve leaves out the first hour, in which the caffeine goes from the stomach into the blood.
:::

::: example ex:tea-night (One cup, three cups)
**What is left of one cup after seven hours?** Seven hours are $7/5 = 1.4$ half-lives:
$$ \qty{90}{mg} \times \left(\tfrac{1}{2}\right)^{\qty{1.4}{}} = \qty{90}{mg} \times \qty{0.379}{} = \qty{34}{mg}. $$

**And if there were three cups,** at eight, at twelve and at four? Each one goes its own way, and at eleven you add what is left:
$$ \qty{11.3}{mg} + \qty{19.6}{mg} + \qty{34.1}{mg} = \qty{65}{mg}. $$

**What does this tell you?** The cup from the morning is nearly gone. The last cup makes more than half of what is left.
:::

Your calculator has no button for this? After 5 hours there are 45 mg, and after 10 hours 22.5 mg. Seven hours are between these, nearer to the first. This is good enough for a kitchen.

@fig:tea-three-cups shows the three cups and their sum. Look at the sum at eight in the morning of the next day. It is not zero, and there the first cup of the new day comes on top.

::: figure fig:tea-three-cups {fig=e1-05-three-cups-add width=1}
Three cups of 90 mg at eight, twelve and four, with a half-life of 5 h. The thick line is the sum.
:::

On the website you can put cups on a day, and you can change the half-life (@fig:tea-day-of-cups).

::: figure fig:tea-day-of-cups {fig=e1-05-day-of-cups width=1 interactive=day-of-cups}
A day with cups of filter coffee at eight, twelve, four and eight. You choose how many cups stand at each hour. The number at eleven at night is what is left of all of them.
:::

## When is the last cup? {#sec:tea-last-cup}

@fig:tea-sleep has the same cup at four different hours. The later it is, the more is left at eleven.

::: figure fig:tea-sleep {fig=e1-05-sleep-line width=1}
What is left at eleven at night of one cup with 90 mg, for a half-life of 5 h.
:::

Does it matter for sleep? In one study people took 400 mg of caffeine, which is four or five cups at once. They took it at bedtime, three hours before, or six hours before. Even with six hours between they slept worse than after a dose with no caffeine in it [@drake2013]. This is much more than one cup, so it does not decide about yours. EFSA says for 100 mg close to bedtime that it can disturb the sleep of some adults [@efsacaffeine2015]. Some, and not all. No table knows which one you are. @lab:tea-caffeine-day has a page for a week of notes, and with it you can begin to look.

## Your half is not mine {#sec:tea-your-half}

Now the other friend, the one who sleeps. @fig:tea-your-half shows half-lives that were measured in groups of people.

::: figure fig:tea-your-half {fig=e1-05-your-half-is-not-mine width=1}
Half-lives of caffeine in groups of people, from the summaries of three papers. The line shows the range from the first to the last person, where the paper gives it [@parsons1978; @knutti1981; @knutti1982].
:::

In 25 healthy adults the half-life was 3.4 hours on average, and it went from 2 to 5. In pregnant women it was 8.3 hours, from 3 to 16 [@knutti1981]. In the last four weeks of a pregnancy the mean was 10.5 hours [@knutti1982]. This is one reason why the authorities have another line for pregnant women. Smoke works the other way. In smokers the half-life was 3.5 hours, and in others 6.0 hours [@parsons1978]. The authors think that smoke makes the liver build more of the enzyme that takes caffeine apart. This is no reason to smoke. Contraceptive pills make the time longer [@grzegorzewski2022]. In two patients whose liver was sick from alcohol it was 60 and 168 hours [@statland1980], and a week has 168 hours. In babies who were born too early it was 103 hours, because their livers are not ready for this work [@aranda1979].

::: example ex:tea-two-people (The same cup in two people)
Both drink 90 mg at four. One has a half-life of 3 h and the other one of 8 h. **What is left at eleven?**

For the first, seven hours are 2.33 half-lives, and $\qty{90}{mg} \times 0.198 = \qty{18}{mg}$ are left. For the second they are 0.875 half-lives, and $\qty{90}{mg} \times 0.545 = \qty{49}{mg}$ are left. The second one has almost three times as much, from the same cup.
:::

So there is a good answer to the question from the beginning of the chapter. The cup was the same, and the livers were not. There can be other reasons too, because people also differ in how strongly they feel the same amount.

::: pitfall pit:tea-gone (Two half-lives are not the end)
After one half-life half is gone, and after two half-lives it is not all gone. A quarter is left. After five half-lives there are still 3 percent.
:::

::: check chk:at-eleven-at-night
1. A cup has 80 mg, and the half-life is 4 h. How much is left after 4, 8 and 12 hours?
2. Somebody drinks two espressos at once in place of one. Does it take twice as long until half is gone?
3. A cup at noon and a cup at six in the evening. Which one matters more at eleven?
4. Why can a table not tell you when you will fall asleep?
:::
