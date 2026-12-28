---
title: How Long Does a Colour Last?
---

A drink is made in January and drunk in June. Its red comes from purple corn. The maker must know in January what the drink will look like in June. This needs one number and one law, and a clear idea of where both stop.

## The law of what is left {#sec:rgo-what-is-left}

In many of these reactions each molecule falls apart by itself or with something that is there in excess, such as water. Then in each hour the same *share* goes. This is a first-order loss, and you know its half-life (@eq:fas-half-life).

::: law law:rgo-colour-left (The colour that is left) {lean="none: a law of decay from the kinetics of reactions, used for a colour"}
If a pigment is lost in a reaction of first order with the half-life $t_{1/2}$, then the share that is left after the time $t$ is
$$ \frac{c}{c_0} = 2^{-t/t_{1/2}}. $$ {#eq:rgo-left}
This holds at one temperature, one pH and one amount of air. If the products take up no light at the same wavelength, the absorbance falls in the same way.
:::

The last sentence is about the instrument. It measures an absorbance, and by the law of Beer and Lambert the absorbance is proportional to the concentration of what takes up the light (@law:bee-beer-lambert). But a brown product takes up some light everywhere. Then the instrument sees "colour" that is not the pigment any more.

::: example ex:rgo-purple-corn (An hour at 121 °C)
**A drink in a hot tank.** *The colour of purple corn in a model drink had a half-life of 3.43 h at 121 °C [@ali2026]. How much of the colour is left after 15, 30 and 60 minutes?*

*Solution.* For 15 min, $t/t_{1/2} = 0.25/3.43 = 0.073$, and $2^{-0.073} = 0.95$. For 30 min it is $2^{-0.146} = 0.90$, and for 60 min it is $2^{-0.292} = 0.82$.

*Check.* The authors found that 17.9 percent was lost after 60 minutes. The law gives 18.3 percent. It fits well, and it must, because the half-life was computed from this same hour. A test with the same data that made the number is no test.
:::

::: figure fig:rgo-colour-left {fig=e3-08-colour-left width=1}
The share that is left, for half-lives of 1 h, 4 h and 16 h, computed with @eq:rgo-left. Left on an even scale, right on a logarithmic one. On the right each law of first order is a straight line.
:::

The right side of @fig:rgo-colour-left is the reason why chemists like the logarithmic scale. A straight line there is the sign of a first-order loss. How good a sign, you will find out in @lab:rgo-a-half-life.

## A half-life that makes no sense {#sec:rgo-no-sense}

The same paper has four half-lives for the same powder: 39.1 h at 50 °C, 4.27 h at 70 °C, 2.22 h at 90 °C, and 3.43 h at 121 °C [@ali2026]. Go through them one after the other.

From 50 °C to 70 °C the loss gets 9.2 times as fast. That is a factor of 3.0 for each 10 °C. From 70 °C to 90 °C it gets only 1.9 times as fast, a factor of 1.4 for each 10 °C. And from 90 °C to 121 °C it gets *slower*. No reaction that we have met so far does that.

What went wrong? Perhaps nothing in the measurement. The tests did not all last the same time. The one at 121 °C ended after one hour, when 82 percent was still there. A half-life from such a test is an extrapolation. It says how long it would take if things went on as in the first hour. And the test at 50 °C ran for 72 hours. At the end 14 percent was left, and @eq:rgo-left gives 28 percent for the half-life in the table. So the loss got faster with time there, or it was not of first order.

Three things follow, and they are good for more than colours. A half-life longer than the test is a forecast. Two half-lives can be compared only when both tests went through the same part of the fall. And a table of rate constants needs a look at its unit. In this one, the unit is printed as "per minute", but three of its four constants fit their half-lives only if they are per hour.

## Warm and short, or cool and long? {#sec:rgo-warm-and-short}

Slices of a red peach dry in 180 minutes at 70 °C and in 270 minutes at 50 °C [@tan2022]. In the warm air each minute costs more pigment. In the cool air there are more minutes. Who wins? In that study the loss was the largest at 70 °C, but the three temperatures did not differ by more than the scatter of the samples.

There was a surprise as well. One of the two main pigments, cyanidin 3-glucoside, *rose* at the beginning and fell later. A law that only knows a fall has no place for this. It may be that the tissue opened and let out more pigment, or that another substance turned into it. The paper does not decide.

So for a real food the question has three parts, and they are the rule of this book: how much, how long, how warm. For a drink at 121 °C for a few minutes the loss is a few percent. For the same drink on a shelf for half a year it can be everything.

## What a colour tells, and what it does not {#sec:rgo-what-it-tells}

| You see | It tells | It does not tell |
| ------------ | ------------ | ------------ |
| meat is brown on top | the iron has lost an electron; it has met a little oxygen for a while | whether there are microbes, and how many |
| meat is bright red | there is much oxygen, or NO or another firm guest | how old it is |
| minced meat is brown inside after cooking | the protein has unfolded | that it was hot enough [@carpenter2024] |
| beans are olive | long heat, or acid | that they are old |
| cabbage water is blue | alkali, or a metal | which of the two |
| a drink is pale | time, light, warmth, or the wrong pH | how many vitamins it has |

The third line needs a word. In minced beef from a pack with much oxygen, the iron is ready to go brown, and it can do so in the pan before the meat has reached the temperature that kills germs [@carpenter2024]. It looks done and is not. So a colour cannot replace a thermometer. The other way round, meat can have reached that temperature and still be pink. In neither direction does the eye know.

::: check chk:how-long-does-a-colour-last
1. A colour has a half-life of 6 weeks. How much is left after 12 weeks, and how much after 3 weeks?
2. A test ran for two days, and 95 percent of the colour was left. The report says "half-life 27 days". What do you want to know?
3. The points of a colour lie on a straight line on a logarithmic scale. What does its slope give you?
4. A pack of minced meat is red on the outside and brown inside. Give a reason that has nothing to do with age.
:::
