---
title: How high, how long
---

Draw a hill of 80 kJ/mol and beside it a hill of 100 kJ/mol. On paper they look nearly alike. In a flask they do not. At 25 °C half of the molecules are over the first hill after twelve seconds. Over the second one it takes ten hours.

The paper hides this, because the height stands in an exponent. Can you learn to look at a height and feel the time?

## A small step, a large factor {#sec:hil-factor}

Volume P2 found the reason. The part of the tries that bring enough energy is $e^{-E_\mathrm{a}/RT}$ (@eq:fas-fraction-above). Add a little to the height, and the part is not a little smaller. It is divided. By how much must the height grow until only one tenth is left? P2 has worked it out in @der:cat-ten-times: by $RT \ln 10$, and at 25 °C this is 5.7 kJ/mol.

Keep this one number in your head for the rest of the volume. 5.7 kJ/mol is a factor of ten. Two such steps are a factor of a hundred, and three are a thousand (@fig:hil-factor-ten-rule).

::: figure fig:hil-factor-ten-rule {fig=o1-07-factor-ten-rule width=1}
Stairs at 25 °C. With each stair of 5.7 kJ/mol, one in ten of the tries is still enough.
:::

Is 5.7 kJ/mol much? To pull one hydrogen atom off methane costs 439 kJ/mol, about 77 such stairs. So a change that is tiny beside the energy of a bond decides whether a reaction is fast or slow. This is why organic chemists care about small things: one more methyl group, another solvent, a little less room.

## From the height to the clock {#sec:hil-height-to-time}

The stairs compare two hills. For a time we need one more thing: how often does a molecule try? A theory of the pass gives the answer, and Chapter 8 of volume P4 derives it. At 25 °C it is 6.2 million million tries in a second, and the surprise is that this number is the same for every reaction. The whole rule for a reaction of one molecule reads

$$ k = \frac{k_\mathrm{B}T}{h}\,e^{-\Delta G^\ddagger/RT}. $$ {#eq:hil-from-height-to-k}

The fraction in front is the number of tries. It has the Boltzmann constant $k_\mathrm{B}$ and the Planck constant $h$ in it. The height is written $\Delta G^\ddagger$, and one reads it "delta G double dagger". It is a Gibbs energy, measured from the valley of the start to the pass. The sign ‡ says that we are on the pass.

We do not derive this rule here. Where a chapter of this volume turns a height into a time, it says "with a rule from P4", and it means @eq:hil-from-height-to-k.

::: example ex:hil-height-and-time (Four hills and their clocks)
How long does half of a substance need to cross a hill of 80 kJ/mol at 25 °C? First the rate constant:
$$ k = \qty{6.21e12}{1/s} \times e^{-80/\qty{2.479}{}} = \qty{6.21e12}{1/s} \times \qty{9.65e-15}{} = \qty{0.060}{1/s}. $$
The half-life of a reaction of the first order is $\ln 2/k$ (@der:fas-half-life), here $0.693/0.060 = \qty{11.6}{s}$.

Now go up in tens. Each 10 kJ/mol divides $k$ by $e^{10/2.479} = 56.5$. So each half-life is 56.5 times the one before. It is 11 minutes for 90 kJ/mol, 10 hours for 100, 24 days for 110, and 3.7 years for 120.
:::

There is a verse in these numbers that is easy to learn. *Eighty, seconds. Ninety, minutes. A hundred, hours. A hundred and ten, weeks. A hundred and twenty, years.* @fig:hil-ladder-of-half-lives goes on in both directions. In the moving picture you set the height and the temperature yourself.

::: figure fig:hil-ladder-of-half-lives {fig=o1-07-ladder-of-half-lives width=1 interactive=hill-slider}
The height of a hill and the half-life at 25 °C, for a reaction of one molecule, with a rule from P4.
:::

Look at the two ends of the picture. Below about 60 kJ/mol a reaction at room temperature is over before you have put the flask down. Above about 130 nobody lives to see it. All the reactions that a person can watch lie in a narrow band between them.

This explains a habit of the laboratory. A chemist who wants to keep something for a while puts it into ice. At 0 °C the hill of 80 kJ/mol has a half-life of 4 minutes instead of 12 seconds. In a bath of dry ice and propanone, at about −78 °C, it would be 14 years. The hill has not grown. The molecules have less to climb it with.

## Warmth helps the high hill more {#sec:hil-warm-hand}

Ten degrees more, and every reaction gets faster. Do all of them gain the same? @fig:hil-who-has-enough shows who can cross. At each energy it gives the share of the tries that bring at least so much, at 25 and at 35 °C. The two lines start at one point, and to the right they part. For a hill of 50 kJ/mol the warm share is 1.9 times the cold one. For 100 kJ/mol it is 3.7 times as large.

::: figure fig:hil-who-has-enough {fig=o1-07-who-has-enough width=0.9}
The share of the tries with at least a given energy, $e^{-E/RT}$, at two temperatures. Each step on the axis upwards is a factor of a thousand.
:::

::: example ex:hil-warm-hand (Ten degrees)
In 1935 chemists in London measured how fast iodide changes places with the iodine of 2-iodooctane. From four temperatures they found an activation energy; our own line through their points gives 75.4 kJ/mol [@hughes1935]. What do ten degrees do, from 25 to 35 °C?
$$ \frac{k_{35}}{k_{25}} = \exp\left(\frac{\qty{75.4}{}}{\qty{0.0083145}{}}\left(\frac{1}{\qty{298.15}{}} - \frac{1}{\qty{308.15}{}}\right)\right) = e^{\qty{0.987}{}} = \qty{2.7}{} $$
The warmth of a hand makes this reaction nearly three times faster.
:::

@fig:hil-higher-gains-more shows the same ten degrees for four hills. The higher the hill, the more it gains.

::: figure fig:hil-higher-gains-more {fig=o1-07-higher-gains-more width=0.8}
How many times faster a reaction gets from 25 to 35 °C, for four activation energies.
:::

Now you can take up the two glow sticks of the first page. The light comes from a reaction, one flash at most for each time that it happens. In warm water the reaction goes, let us say, eight times faster than in ice. Then there are eight times as many flashes in each second, and the stick is bright. But the filling of the stick is used up eight times sooner. @fig:hil-two-sticks draws the light of both against the time. The curves do not look alike at all, and the areas under them are the same.

::: figure fig:hil-two-sticks {fig=o1-07-two-sticks width=1}
Two sticks with the same filling, computed with rate constants in the ratio 8 to 1. The area under a curve is all the light that the stick gives. It is the same for both.
:::

So the answer would be: both made the same amount of light, one in a hurry and the other slowly. This holds if the same part of the reactions gives a flash in the warm stick as in the cold one. Nothing in our sum says so. An exercise at the end of the chapter asks how you could find out.

## Two ways out of one valley {#sec:hil-two-hills}

So far each molecule had one way. In organic chemistry it often has two. One molecule can lose a hydrogen atom here or there, or a partner can come to it from the left or from the right. The start is the same, the passes are different, and so are the products. How much of each do you get?

::: derivation der:hil-ratio-from-difference (Two hills from one valley)
The substance A turns into B over a pass of the height $\Delta G^\ddagger_\mathrm{B}$ and into C over a pass of the height $\Delta G^\ddagger_\mathrm{C}$. Both ways start in the same valley, so both rates have the same concentration in them:
$$ \text{rate to B} = k_\mathrm{B}\,[\mathrm{A}], \qquad \text{rate to C} = k_\mathrm{C}\,[\mathrm{A}]. $$
Divide the two. The concentration drops out, and with it the time. At each moment B and C are made in the ratio $k_\mathrm{B}/k_\mathrm{C}$, so all that has been made stands in this ratio too. Now put in the heights. The number of tries is the same for both and drops out as well:
$$ \frac{\text{amount of B}}{\text{amount of C}} = \frac{e^{-\Delta G^\ddagger_\mathrm{B}/RT}}{e^{-\Delta G^\ddagger_\mathrm{C}/RT}} = e^{\Delta/RT}, \qquad \Delta = \Delta G^\ddagger_\mathrm{C} - \Delta G^\ddagger_\mathrm{B}. $$ {#eq:hil-ratio}
:::

::: lean der:hil-ratio-from-difference
**A computer checked this.** Lean checked the step from the two rates to @eq:hil-ratio, for all heights and each temperature above zero. The lower pass always has the larger constant. Two things went in as they are: at the start there is no B and no C, and both ways have the same number of tries. In real reactions the two numbers differ, often by a small factor.
:::

Only the *difference* of the two hills counts. Whether they are 60 and 66 or 120 and 126 kJ/mol high changes the time that you wait, and not the shares that you find.

::: example ex:hil-ratio-table (Small differences, large shares)
One hill is 6 kJ/mol lower than the other. At 25 °C the ratio is $e^{6/2.479} = 11.2$. For each molecule that takes the higher way, eleven take the lower. This is the answer to the question before the chapter.

| Difference (kJ/mol) | Ratio at 25 °C | Share of the lower way |
|--:|--:|--:|
| 0 | 1 | 50 % |
| 1 | 1.5 | 60 % |
| 2 | 2.2 | 69 % |
| 5 | 7.5 | 88 % |
| 5.7 | 10 | 91 % |
| 11.4 | 99 | 99 % |
| 20 | 3190 | 99.97 % |
:::

Read the third line again. A difference of 2 kJ/mol, less than the $RT$ of the room, gives more than two to one. And read the last one. With 20 kJ/mol nobody will ever notice the second product. @fig:hil-ratio-from-two-hills draws the shares as streams. In the moving picture you set the height of one hill.

::: figure fig:hil-ratio-from-two-hills {fig=o1-07-ratio-from-two-hills width=1 interactive=two-hills-slider}
One valley, two passes. The pass to the left is 5.7 kJ/mol lower, and ten molecules go there for each one that goes to the right. The width of a stream is its share. (The step between the passes is drawn three times too large.)
:::

You can also go the other way round. When you know the shares, you know the difference: $\Delta = RT \ln(\text{ratio})$. Chemists measure the shares of two products and say by how much one pass was lower. In Chapters 9 to 12 we do this again and again.

::: remark rem:hil-two-conditions (When the rule holds)
The rule has two conditions, and you should ask for both each time.

1. *One valley.* Both ways start from the same substance, or from forms of it that change into each other much faster than they react.
2. *No way back.* A product that has formed stays. If B can climb back over its pass, it gets a second chance, and in the end the depths of the valleys decide and not the heights of the passes. Chapter 11 shows a reaction that does both, cold and warm.
:::

Look also at what does *not* stand in @eq:hil-ratio. How deep B and C lie below the start is not in it. The more stable product is not made faster because it is more stable. It is made faster only if its pass is lower. Often the two go together, and @sec:the-pass-looks-like-its-neighbour says why. But it is not the same thing.

## Two heights {#sec:hil-two-heights}

The careful reader has seen two letters for the height, $E_\mathrm{a}$ and $\Delta G^\ddagger$. They are two ways to measure a hill.

- $E_\mathrm{a}$ comes from the *slope*: you measure rates at several temperatures and draw the line of Arrhenius. It is an energy.
- $\Delta G^\ddagger$ comes from *one* rate constant at one temperature, by @eq:hil-from-height-to-k. It is a Gibbs energy. So it also counts how narrow the pass is, that is, how well the molecules must be placed to get over.

How far apart can they be? For the iodide of 1935 the line gives $E_\mathrm{a} = \qty{75}{kJ/mol}$, and the rate constant that the line has at 25 °C, $\qty{7.7e-4}{L/(mol.s)}$, gives $\Delta G^\ddagger = \qty{91}{kJ/mol}$ for solutions of 1 mol/L. The 16 kJ/mol between them are no error. Two particles have to meet in the right way, and this makes the pass narrow. For a molecule that reacts by itself the two are often closer.

For a time, or for shares from one valley, use $\Delta G^\ddagger$. If you only have two values of $E_\mathrm{a}$, @eq:hil-ratio holds with them when the two ways have the same pre-exponential factor $A$, and you should say that you assume it.

The rule also compares two different substances. Then each hill is measured from its own valley.

::: example ex:hil-neopentyl-gap (One group in the way)
Ethoxide takes the place of bromide in bromoethane with $k_2 = \qty{1.95e-3}{L/(mol.s)}$ at 55 °C. In 1-bromo-2,2-dimethylpropane (neopentyl bromide) there are three methyl groups beside the place of the reaction, and $k_2$ is only $\qty{8.26e-9}{L/(mol.s)}$ [@dostrovsky1946]. How much higher is the second hill?

The ratio is 236,000, or 1 to $4.2 \times 10^{-6}$. At 55 °C, $RT = \qty{2.728}{kJ/mol}$, and
$$ \Delta = \qty{2.728}{kJ/mol} \times \ln\left(\qty{2.36e5}{}\right) = \qty{34}{kJ/mol}. $$
The rule of the stairs agrees: 236,000 is a little more than five factors of ten, each worth 6.3 kJ/mol at this temperature.
:::

The paper also has the lines of Arrhenius for both. They give 22 kJ/mol more for $E_\mathrm{a}$, and a factor $A$ that is 91 times smaller, which counts as $\qty{2.728}{kJ/mol} \times \ln 91 = \qty{12}{kJ/mol}$. Together this is the 34 again: a higher pass, and a narrower one. Chapter 8 asks what three methyl groups have to do with it.

@fig:hil-check-ratio is for you.

::: figure fig:hil-check-ratio {fig=o1-07-check-ratio width=0.8}
Two passes from one valley, 3 kJ/mol apart, at three temperatures. One of the three pairs of bars belongs to −78 °C, one to 25 °C and one to 100 °C.
:::

::: check chk:how-high-how-long
1. Which pair of bars in @fig:hil-check-ratio belongs to which temperature? Say it first without a sum.
2. A reaction has a half-life of an hour at 25 °C. About how high is its hill? What is the half-life when a catalyst lowers the hill by 11.4 kJ/mol?
3. You need the lower way with 99 percent. By how much must the hills differ at 25 °C?
4. Two products from one valley come in the ratio 3 to 1 after ten minutes. What is the ratio after an hour, if nothing goes back?
5. "B is 30 kJ/mol more stable than C, so there is more B." What is missing in this sentence?
:::

We have talked about passes and valleys as if everybody could tell them apart. On a drawing it is easy. But what does it mean for a molecule to be on a pass?
