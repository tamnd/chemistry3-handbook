---
title: Blood breathes
---

Nobody can hold the breath for long. After a while a person *must* breathe. What tells the body to? In most cases it is not a lack of oxygen. It is carbon dioxide that piles up, and the body notices it by the pH. Breathing is a part of the way in which blood holds its pH. How this works was the story of @sec:buf-two-doors in *Chemistry 3.0*, Volume P2. Here we ask only one new question about it. The $\mathrm{p}K_\mathrm{a}$ of this buffer is 6.1, and the blood is at 7.4. By the rules of one it should be a bad buffer. *Why does the body trust it?*

## The numbers {#sec:wat-blood-numbers}

Carbon dioxide in water takes up a molecule of water and gives a proton away. We count both together:

$$ \ce{CO2 + H2O <=> HCO3- + H+} $$

$$ \mathrm{pH} = \qty{6.1}{} + \log \frac{[\ce{HCO3-}]}{[\ce{CO2}]} $$

In blood at 37 °C there are about 24 mmol/L of $\ce{HCO3-}$ and 1.2 mmol/L of dissolved $\ce{CO2}$ (@sec:buf-blood-ph). The ratio is 20, its logarithm is 1.3, and the pH is 7.4. There is 20 times more of one form than of the other. As a taker of acid it looks good, but where does the $\ce{CO2}$ go that it makes?

::: figure fig:wat-bottle {fig=b1-02-closed-and-open-bottle width=1}
The same acid goes into two equal bottles with the buffer of blood. Left, the bottle is closed, and the new carbon dioxide stays in it. Right, the bottle is open to an air that holds the dissolved carbon dioxide at 1.2 mmol/L, and the new carbon dioxide leaves. Computed for 2 mmol/L of acid. One dot is 0.4 mmol/L.
:::

::: example ex:wat-blood (The closed bottle and the open one)
Add 2.0 mmol/L of acid to the buffer of blood, once closed and once open. Which pH do you get?

*Solution.* Each time 2.0 mmol/L of $\ce{HCO3-}$ is used up, and 22 mmol/L is left. In the *closed* bottle the same amount of $\ce{CO2}$ appears, so there are 3.2 mmol/L of it:

$$ \mathrm{pH} = \qty{6.1}{} + \log \frac{22}{\qty{3.2}{}} = \qty{6.94}{} $$

In the *open* bottle the new $\ce{CO2}$ leaves, and 1.2 mmol/L stays:

$$ \mathrm{pH} = \qty{6.1}{} + \log \frac{22}{\qty{1.2}{}} = \qty{7.36}{} $$

*Check.* Closed, the ratio falls from 20 to 6.9, nearly a factor of three, and half a unit is right for this. Open, it falls from 20 to 18.3, a factor of 0.92, and $\log 0.92 = -0.04$.
:::

The two bottles are a sum on paper. Nobody closes a bottle over an acid and baking soda, because the gas can burst it.

The closed bottle loses 0.46, the open one 0.04. The same molecules do more than ten times as well when one of them can leave.

## Better than the best {#sec:wat-better}

Perhaps this is only a repair of a bad choice. Would a buffer with $\mathrm{p}K_\mathrm{a} = 7.4$ not be better still, in a closed bottle? Give it every chance: as much substance as the blood has, 25.2 mmol/L, half and half. After 2.0 mmol/L of acid it has 10.6 of one form and 14.6 of the other.

$$ \mathrm{pH} = \qty{7.4}{} + \log \frac{\qty{10.6}{}}{\qty{14.6}{}} = \qty{7.26}{} $$

The best closed buffer loses 0.14, more than three times as much as the "bad" open one. So the rule of one unit is a rule for *closed* vessels. As soon as one form can come and go, the distance from the $\mathrm{p}K_\mathrm{a}$ no longer does harm. It even helps: far above the $\mathrm{p}K_\mathrm{a}$ there is a large store of $\ce{HCO3-}$ for a small, constant amount of $\ce{CO2}$. One of the problems lets you prove it.

## Two hands on the ratio {#sec:wat-two-hands}

Look at the formula once more. Only the ratio counts, and there are two ways to set it.

::: figure fig:wat-two-ways {fig=b1-02-blood-two-ways interactive=blood-two-ways width=1}
A balance with $\ce{HCO3-}$ on one side and $\ce{CO2}$ on the other. The lungs set the right side within minutes, and the kidneys set the left side within hours and days. The pointer stands at pH 7.4. On the screen you can change each side, add acid, close or open the bottle and read the pH.
:::

The lungs are fast. After the 2 mmol/L of acid, 0.04 is still missing. If a person breathes a bit deeper, the $\ce{CO2}$ falls from 1.2 to 1.1 mmol/L, and $22/1.1 = 20$ gives 7.4 again. The kidneys are slow, but they do what the lungs cannot: they bring back the lost $\ce{HCO3-}$. And blood has more in its safe than this one buffer. Its proteins with their histidines take a good part of the acid as well, and we have left them out.

These few lines explain a principle. They are no way to read a blood test. A laboratory measures more than two numbers, and what they mean for a person is a question for a doctor.

::: check chk:blood-breathes
1. In @fig:wat-more-co2 the dissolved $\ce{CO2}$ has gone up from 1.2 to 1.5 mmol/L. Does the pH rise or fall, and by how much?
2. Why does the pH of a closed bottle fall more than that of an open one?
3. Which two organs hold the two sides of the balance, and which one is faster?
4. A drink with bubbles stands open on the table. Does its pH go up or down with time?
:::

::: figure fig:wat-more-co2 {fig=b1-02-check-more-co2 width=0.8}
The buffer of blood with more dissolved carbon dioxide. The $\ce{HCO3-}$ stays at 24 mmol/L.
:::
