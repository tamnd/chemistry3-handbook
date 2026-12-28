---
title: The Week Without Typhoid
---

## A line that falls {#sec:tap-falls}

Typhoid comes from a bacterium that lives in people. It leaves them with the waste, and in the years around 1900 the waste of one town was the drinking water of the next one down the river. In Cincinnati, on the Ohio, 43 of every 100,000 people died of it in a mean year between 1889 and 1907. Then the line falls (@fig:tap-typhoid-falls).

::: figure fig:tap-typhoid-falls {fig=e2-09-typhoid-falls width=1}
Deaths from typhoid in each year for 100,000 people, in Cincinnati, which drank a large river, and in New York, which drank from lakes in the hills. Dots: counted. The dashed mark: the year in which the paper sets the first step for cleaner water. Data: [@phillips2020; @vanderslott2019], CC BY 4.0. We divided the deaths of each year by the people, who are themselves an estimate between two counts.
:::

Read the figure with three questions.

*What fell?* In 1906 it was 61.6 deaths for 100,000 people, in 1908 it was 15.6, and in 1910 it was 7.5. The mean of the years 1909 to 1918 is 7.2. That is a sixth of the mean before.

*What was done?* Cincinnati built a works that settles and filters the river, and it added chlorine. The first of these steps has the date 1908.

*What does New York say?* It had 17 deaths in a mean year of the same period, long before chlorine. Its water came out of hills with few people. The best filter is a river that nobody has used before you.

There was no day on which typhoid ended. Look at the weeks instead. In 1906 only 2 of 52 weeks passed without a death from it in Cincinnati. In 1908 it was 18 weeks, in 1915 it was 29, in 1923 it was 42, and in 1931 it was 50 [@phillips2020]. A week without typhoid was rare at first, and at the end it was the rule. No bell rang for it.

## The strong form and the weak form {#sec:tap-hocl}

Sand holds most germs, and not all. For the rest the works adds chlorine. It does not stay chlorine there. In clean water almost all of it turns into chloride and *hypochlorous acid*, HOCl. How this happens stands in I1 (@sec:hal-in-the-water). For us one fact counts. HOCl is a weak acid, and in the pH of tap water it shares the work with its ion:
$$ \ce{HOCl + H2O <=> H3O+ + OCl-}, \qquad \mathrm{p}K_\mathrm{a} = \qty{7.55}{}. $$ {#eq:tap-hocl}
The value is for 25 °C, from the table of Wagman and colleagues [@wagman1982].

::: figure fig:tap-hocl-model {fig=e2-09-hocl-model width=1}
Hypochlorous acid and its ion. The acid has no charge and can get into a germ. The ion has a charge, and the germ keeps it out better. The shape of the acid is measured [@cccbdbhocl2022]. We drew the ion with the same distance between its two atoms.
:::

The two are not equally good. The acid is a small molecule without a charge, a little like water. It gets through the skin of a germ. The ion has a negative charge and stays outside more often (@sec:mvl-charge). So the acid is the strong form [@dwichlorine2026]. Inside it takes electrons at many places at once: from proteins, from the sulfur in them, from the molecules that carry the energy [@wikipediahypochlorousacid2026]. A germ can repair one kind of damage. It cannot repair everything at the same time.

::: example ex:tap-hocl (How much of it is the strong form?)
The water of a works has pH 7.0. How much of the chlorine is HOCl? And how much is it at pH 8.0?

A guess first: one step on the scale of pH is small, so perhaps a little less.

The sum: from @eq:buf-ratio the ratio of ion to acid is $10^{\mathrm{pH} - \mathrm{p}K_\mathrm{a}}$. The share of the acid is
$$ x = \frac{1}{1 + 10^{\mathrm{pH} - \mathrm{p}K_\mathrm{a}}}. $$ {#eq:tap-share}
At pH 7.0 the ratio is $10^{-0.55} = 0.28$, and $x = 1/1.28 = 0.78$. At pH 8.0 it is $10^{0.45} = 2.8$, and $x = 1/3.8 = 0.26$.

*What this means:* the works put in the same amount of chlorine, and at pH 8 only a third as much of it is in the strong form. Nobody can see this in the number "mg of chlorine in a litre". You must read the pH beside it.
:::

::: figure fig:tap-hocl-against-ph {fig=e2-09-hocl-against-ph width=1}
The share of HOCl and of its ion against the pH. The band is the range of the tap water of Rennes in 2025, 7.3 to 8.3. The lines are computed with @eq:tap-share, and the band is measured [@hubeau2026].
:::

Now look at the band in @fig:tap-hocl-against-ph. The town of Rennes, in the west of France, has published each sample of its tap water of 2025, and we will come back to it. Its water had a pH between 7.3 and 8.3. From one end of the band to the other the strong form falls from 64 to 15 percent. Water with a higher pH is kinder to pipes, because it dissolves less lead from them [@wikipediawaterpurification2026]. So a works cannot choose the pH with only the chlorine in mind. It must give the weaker mixture more time.

## Time and dose {#sec:tap-time}

A germ does not die in the moment in which it meets the chlorine. In 1908 Harriette Chick found a law for it, and it is one that you know [@wikipediaharriettechick2026]. In each minute the same share of the germs that are left loses its life. This is a reaction of the first order (@eq:fas-first-order). If 90 percent are gone after one stretch of time, 99 percent are gone after two of them, and 99.9 percent after three.

So time helps. A higher concentration helps as well, and for many germs only the product of the two counts, milligrams in a litre times minutes. But the germs differ, and they differ by powers of ten.

::: figure fig:tap-time-and-dose {fig=e2-09-time-and-dose width=1}
Left: the law of Chick. After each stretch of time a tenth is left. Computed, with an invented unit of time. Right: what it took to stop 90 percent of the germ *Cryptosporidium* in a laboratory, as concentration times minutes. Each step of the scale is a factor of ten. Data: [@korich1990]. This is a measurement for works, and no rule for a household.
:::

The right side of @fig:tap-time-and-dose shows the limit of chlorine. *Cryptosporidium* is a parasite that travels in a shell. In 1990 a laboratory measured what stops it. Ozone needed 5 units of concentration times minutes, and chlorine needed about 7200. The authors wrote that, with the possible exception of ozone, disinfection by itself should not be expected to stop it in drinking water [@korich1990].

Three years later a whole town learned this. In March 1993 one of the two works of Milwaukee, on Lake Michigan, let more grains through its filter than before. The turbidity of its water rose for two weeks. The parasite came through with the grains. A survey by telephone let the authors estimate that 403,000 people had diarrhoea from it [@mackenzie1994]. Chlorine cannot do much against the shell. The salt and the sand must hold it back, and there they did not.

Do you see why a works is a row of doors? What one step cannot do, another one can. Typhoid bacteria fall to the chlorine. The parasite with the shell must be caught by the flocs and the sand.

## Something for the way {#sec:tap-residual}

Why add chlorine when the sand and the settling did their work? There is a second reason, and it lies behind the works. The water now runs for hours or days through many kilometres of pipe. The pipe has joints, and on its wall lives a thin film of bacteria. A lamp of ultraviolet light in the works also stops germs, and well. But light stays in the works. It leaves nothing in the water [@wikipediawaterpurification2026]. A little chlorine goes along to the last house.

On the way it gets less. It takes electrons from the film, from the iron of the pipe and from the brown matter that is left. In Rennes half of the samples of 2025 had more than 0.19 mg of free chlorine in a litre, and half had less. The highest had 0.55 mg, and in some samples none was found [@hubeau2026]. So a zero at a tap need not mean that nobody added any. The chlorine can be used up on the way.

Some people smell it when they fill the glass. You may say "there is chlorine in my water, something is wrong". Turn the sentence around. The smell says that somebody thought of the pipe.

**This is work for a works.** People measure there all day, and they know what is in their water. No line of this chapter says how to treat water at home, and none says how much of anything to add. In a home chlorine stands as a bottle of bleach. It never meets an acid or another cleaner (@sec:scl-rule, @sec:lau-other-bleach). In an emergency follow the public advice of your town. In England and Wales, for example, the inspectors explain on one page what to do when a town sends out the notice to boil the water [@dwiboil2026].

## Clean water, or something else? {#sec:tap-something-else}

Back to the line that falls. In 1908 Cincinnati started its works, and in 1910 there were fewer funerals. So clean water saved these people. Is that proved?

Not by one line. Something else can have changed in the same years, and much did (@fig:tap-something-else). To find out, you need many towns that took their steps in different years. Then you ask whether each line falls after *its own* date.

::: figure fig:tap-something-else {fig=e2-09-clean-water-or-something-else width=1}
What can make the line fall. The arrows go from a cause to the deaths. Some causes come with the works, others would have come without it [@phillips2020]. A drawing of the question, and no result.
:::

Two groups of economists did this for the large cities of the United States, and they came to different answers.

David Cutler and Grant Miller took large cities and the first decades of the century. They found that filters and chlorine explain nearly half of the fall of *all* deaths in these cities, and three quarters of that of the infants [@cutler2005]. The number is large, and it was quoted often.

Mark Anderson, Kerwin Charles and Daniel Rees did the sum again in 2022, with 25 cities from 1900 to 1940. They found that a filter lowered the deaths of infants by 11 to 12 percent. None of the other steps that they studied seems to have added to the fall of the deaths, and chlorine is among them [@anderson2022].

What do the two *agree* on? That filters saved infants. What they quarrel about is how many, and how much is left for chlorine. On typhoid by itself the paper with our data found a clear direction: the more a city had spent on water and sewers, the less typhoid spread in it [@phillips2020].

Keep the two questions apart. "Does chlorine stop a germ, and how fast?" is a question for a laboratory, and there it has an answer for each germ. "How many of the lives saved between 1900 and 1940 were saved by water?" is a question for a statistician. That one is open.

::: check chk:tap-chlorine
@fig:tap-check-chlorine shows two works with the same amount of chlorine in each litre.

1. Which works has more of the strong form, the one with pH 7 or the one with pH 8? How many times more?
2. What can the other works do, if it wants to keep its pH?
3. Ten minutes stop 90 percent of a germ. The germ follows the law of Chick. How many percent are stopped after half an hour?
4. A town has a perfect lamp of ultraviolet light, and no chlorine. What do you ask about its pipes?
:::

::: figure fig:tap-check-chlorine {fig=e2-09-check-chlorine width=1}
For @chk:tap-chlorine. Two works, the same chlorine, and two values of the pH. Invented works. The shares are left out.
:::
