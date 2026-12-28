---
title: What Spoils a Food
---

An apple with a brown cut, bread with a green spot, a soft biscuit and a bottle of oil that smells of old paint: all four are "gone bad". But four different things have happened. If you want to keep a food, you must know first which one you are up against.

## Four causes, four signs {#sec:hur-four-causes}

*Microbes* live on the food. Bacteria, yeasts and moulds eat it and leave their own products in it: acid, gas, slime, colours, and sometimes a poison. They start from a few cells and become many. They need water, food and the right warmth.

*Enzymes* are the tools of the plant or the animal, and they go on working when it is cut or dead (@def:enz-enzyme). An enzyme of the apple joins oxygen to some of its molecules, and brown stuff comes out. An enzyme does not multiply. A cut surface browns in minutes, and heat stops it, because an enzyme is a protein and unfolds (@def:fld-denaturation).

*Air* brings oxygen. It joins the fats at their weak places, slowly at first and then fast. Chapter 7 is about it (@sec:oil-not-a-microbe). Nobody lives there, so dryness does not help.

*Water* comes or goes. A biscuit gets soft in damp air, and a loaf gets hard. Often this is the least harmful of the four. But it can open the door to the first one.

::: figure fig:hur-four-causes {fig=e3-11-four-causes width=1}
Four causes, with the sign that you see, the speed and what stops them. The times are rough.
:::

The last row of @fig:hur-four-causes is the plan for the rest of this chapter. Look at how different the four columns are. Heat helps against microbes and enzymes and makes the work of air faster. A closed pack without oxygen helps against air and against moulds. It does not stop the microbes that live without oxygen, and one of these is the most dangerous of all.

## From one to a million {#sec:hur-doubling}

Why do microbes count for so much more than the other three? Because they become more. One cell divides, and there are two. Then there are four, and then eight. In a warm and wet food a fast bacterium can do this in about 20 minutes. We take this number as a model, and we call the time for one doubling $t_2$.

After $n$ doublings one cell has become $2^n$ cells. Ten doublings are 1024, so nearly a factor of 1000. Twenty doublings are a million.

$$ N = N_0 \cdot 2^{t/t_2} $$ {#eq:hur-doubling}

::: figure fig:hur-doubling {fig=e3-11-doubling width=1}
Growth in the model with a doubling every 20 minutes, from 10 cells. Left, on a plain scale nothing seems to happen for hours. Right, on a scale with powers of ten it is a straight line from the first minute.
:::

Both sides of @fig:hur-doubling show the same numbers. On the left the food seems fine until hour five, and then the curve goes up like a wall. On the right you see that nothing special happens at hour five. The line was on its way all the time. This is the scale that we need in this chapter, and it is the scale of the logarithm (@sec:the-logarithm-of-a-quantity).

::: example ex:hur-doubling (Two hours of delay)
**What does a small delay do?** *A food has 100 cells of a bacterium in each gram. In the model they double every 20 minutes. How many are there after 2 hours, and after 6 hours? And what would you get if the food had only 10 cells in a gram at the start?*

*Solution.* Two hours are 6 doublings, $2^6 = 64$, so there are 6400 cells in a gram. Six hours are 18 doublings, $2^{18} = 262\,000$, so there are $2.6 \times 10^7$. With 10 cells at the start it is ten times less each time: 640 and $2.6 \times 10^6$.

*Check.* Ten times fewer cells at the start buy the time in which 10 becomes 100. This is $\log_2 10 = 3.3$ doublings, or 66 minutes, and not more. A clean start helps, and it does not help for long. Real cells also need a time to settle in before they divide, and they stop when the food gets short or sour. The model leaves out both.
:::

## The ones that give no sign {#sec:hur-no-sign}

Now comes the most important point of this section. You may think that a bad food tells you so. Your nose is good at finding some microbes, and these are mostly the harmless spoilers. They break down protein and fat, and small molecules with a strong smell get out. They are loud.

The ones that make people ill are often quiet. A few hundred cells of *Salmonella* in a food are far too few to change it. *Listeria monocytogenes*, from now on *Listeria*, grows in the cold of a refrigerator [@wikipedialisteria2026], where most spoilers are slow. And *Clostridium botulinum* makes a poison that you cannot see, smell or taste [@cdcbotulism2026]. So "it smells good" is a report on the spoilers. It says nothing about the others.

::: figure fig:hur-check-who {fig=e3-11-check-who-did-it width=1}
For the check question 1. Four foods and what somebody has seen.
:::

This is the reason why food offices do not ask noses. They ask three other things: how many could be in the food at the start, what was done to it, and how long it stood at which temperature. In the next section we put the second of these questions into a number.

::: check chk:what-spoils-a-food
1. Look at @fig:hur-check-who. Which cause fits each of the four foods, and which sign tells you?
2. In the model of @eq:hur-doubling a food has 1000 cells in a gram after 3 hours. How many were there at the start?
3. A pack of sliced cheese is filled with a gas without oxygen. Which of the four causes does this slow down, and which not?
4. "I smelled at the ham, and it is fine." What does this person know now, and what not?
:::
