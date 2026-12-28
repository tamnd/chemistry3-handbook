---
title: Who lives at the fence?
---

A map with rings shows houses. It does not show who lives in them, or why. And when several people in one of these houses fall ill, the map does not say if the plant has to do with it. This section takes both questions, and the second one needs numbers.

## Who had the choice? {#sec:rtk-who-chose}

::: figure fig:rtk-who-had-the-choice {fig=t4-14-who-had-the-choice width=1}
Two ways for a family to end beside a plant.
:::

In the upper row of @fig:rtk-who-had-the-choice the family was there first. When the plant came, the price of the house fell, and now they cannot sell it for enough to buy another one. In the lower row the plant was there first. The family came since the rent was low.

"They knew what they were moving to" fits neither row. The first family did not move. The second one chose, but between which doors?

::: definition def:rtk-fence-line-community (Fence-line community) {lean="none: a definition, with nothing to prove"}
A **fence-line community** is the group of people who live close to the fence of a plant, so close that its noise, its smell, its releases and its accidents reach them first.
:::

Can one see in numbers who these people are? For the United States a study put two public records side by side, for 712 large plants. One says who works there. The other one says what the plants release and who lives where it goes [@ash2018].

::: figure fig:rtk-shares-at-the-fence {fig=t4-14-shares-at-the-fence width=1}
Who has the exposure, and who has the jobs? Shares of two groups in percent, for 712 large plants in the United States [@ash2018].
:::

If the plants gave as much as they take, the bars of a group would have the same height. They do not (@fig:rtk-shares-at-the-fence). Black people carried 17.4 percent of the exposure to the poisons and had 10.8 percent of the jobs. Of the better paid jobs they had 6.9 percent. For Hispanic people the picture is the same. The study also looked if plants with more risk for the neighbours give more jobs, and it found no sign of this.

A single place shows it even more sharply. In St. James Parish in Louisiana 49 percent of the people were African American. A study of 2003 looked at eleven plants there. Between 5 and 19 percent of their staff were African American [@wikipediacanceralley2026]. The association of the industry disputes what is said about this region and its illnesses. The shares of the staff are a count.

## A hundred towns without a plant {#sec:rtk-hundred-towns}

Now to the illness. In a town beside a plant nine people fall ill with the same disease in one year. The usual number for a town of this size is five. Nearly twice as many! Is it the plant?

::: example ex:rtk-hundred-towns (A hundred equal towns)
*The question.* A disease hits five people a year in a town of a given size, on average and by chance. Take a hundred such towns. In how many of them do nine or more people fall ill in one year?

*The plan.* Add up the law for rare events with the mean 5 from 0 to 8 cases, and take the rest (@eq:cha-poisson).

$$ P(9 \text{ or more}) = 1 - \sum_{k=0}^{8} \frac{5^k}{k!}\,\mathrm{e}^{-5} = 1 - 0.932 = 0.068 . $$

Of a hundred towns about seven have nine or more.

*Look back.* None of these towns has a plant. If you go through a whole country and look for towns with many cases, you will find some, every year. Next year they are others.
:::

::: figure fig:rtk-hundred-towns {fig=t4-14-hundred-towns width=1 interactive=rtk-hundred-towns}
A hundred equal towns in one year, drawn by a program. The red ones have nine cases or more. In the moving figure you choose the mean and the limit, and you go to another year.
:::

Look at the two towns side by side with 10 and 2 cases in the first row of @fig:rtk-hundred-towns. If you lived in the first one, you would ask questions, and you would be right to ask. But the number by itself cannot tell your town from the other six.

This has a name in the work of health authorities: a cluster. A review went through 428 investigations of clusters of cancer in the United States over twenty years. For 72 of the cancers more cases than usual were confirmed. Three of these were linked to a suspected exposure, and in one case a clear cause was found [@goodman2012].

There is a trap in how such clusters are found. Somebody sees the cases first, and then draws the border around them. It is like shooting at a barn and painting the target around the holes. The honest way is to draw the border first, from the map or from the plan of the town. Then you count.

## Seventeen of seven thousand {#sec:rtk-seventeen}

And after a real accident? Then the plant did it, one would think, and there is no doubt.

::: example ex:rtk-seventeen-of-seven-thousand (What a small number can carry)
*The question.* Thirty years after Bhopal, researchers used a large survey of India. 17 of 7031 men in it said that they had a cancer. The study found an eight times higher rate for men who were born within 100 km of Bhopal in 1985, just after the leak [@mccord2023]. How much can such a number carry?

*The plan.* First the scatter of the count. The root of 17 is 4.1 (@eq:cha-root). So the same survey, done again, could well find 13 or 21.

These 17 must then be divided: born in 1985 or not, near or far. In each corner of the table only a few cases are left, and a few cases scatter most of all. The authors did a second calculation in another form. It gave a factor of 3.36, with a range from 0.1 to 111.8.

*Look back.* Such a range contains "a tenth as many", "no difference" and "a hundred times as many". The result is a reason to look closer. It is not yet a proof, and the authors say themselves who is missing: those who moved away, and those who died before.
:::

::: figure fig:rtk-small-numbers {fig=t4-14-small-numbers width=1}
Left, the scatter of 17 cases beside that of 170 cases, divided by ten. Right, the second result of the study with its range [@mccord2023]. The scale on the right goes in steps of ten.
:::

Does this mean that nothing happened in Bhopal? No. That the gas harmed people is not in doubt at all (@sec:rtk-five-off). The doubt is about *one* late effect, in *one* group, in *one* survey. A good reader keeps these apart.

## What can a study show? {#sec:rtk-what-a-study}

A review of 2026 collected the studies on cancer near plants for oil and chemicals. 53 of them were good enough to be included. Many found more cancer near the plants, that is, an association. But 29 of the 53 did not correct for other causes, such as smoking or poverty. Two studies compared the ill with the healthy one by one, and they found no significant direct link. And the authors warn that a study which finds nothing is printed less often [@simon2026].

What would you want to see before you say "because of"?

- *The border was drawn first.*
- *The exposure was measured,* and not only the distance to the fence.
- *Other causes were counted,* and above all smoking, age, income and work.
- *More exposure goes with more illness,* step by step.
- *Somebody else found it too,* in another place.

Hardly any study has all five. Each one that is missing leaves a door open, and the door has two sides. A study without these points does not show that the plant did it. *It does not show that the plant is harmless either.* "We found no proof" can mean that there is nothing. It can also mean that nobody looked well enough. Ask how large an effect the study could have seen at all.

So more illness beside a plant is a reason to look. And one need not wait for the last study to repair a leaking valve.

> **Your own health** is not a question for this book. If you feel ill, or if you are worried about your place, talk to a doctor, and tell him or her where you live and work.

::: check chk:who-lives-at-the-fence
1. A newspaper writes: "The town beside the plant has eight cases in place of five. The plant makes people ill." Name two reasons for care.
2. The firm answers: "No study has proved any harm, so there is none." What is wrong with this?
3. A town has 100 cases a year on average. This year it has 180. Is this like 9 in place of 5?
4. In @fig:rtk-shares-at-the-fence, by which factor is the share of the exposure of Black people larger than their share of the better paid jobs?
:::
