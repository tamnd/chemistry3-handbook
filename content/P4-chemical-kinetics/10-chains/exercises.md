---
title: Problems
---

One star is a first step. Two stars need two ideas, or a graph. Three stars can take an evening, and each of them has a hint in the solutions. Guess the answer before you compute it, and write the guess down. Substances with the names A, B, X, Y and M are invented, and so are their numbers. All of this is work on paper.

## First steps

::: exercise exr:whl-name-the-steps {level=1 kind=context views=true}
Oil goes bad in air by a chain. RH is a molecule of the oil, and AH is an antioxidant. The dot marks a carrier, but one of the radicals here is too lazy to be one.

- *(a)* $\ce{R^. + O2 -> ROO^.}$
- *(b)* $\ce{ROO^. + RH -> ROOH + R^.}$
- *(c)* $\ce{ROO^.}$ and $\ce{ROO^.}$ give molecules without a dot
- *(d)* $\ce{ROO^. + AH -> ROOH + A^.}$
- *(e)* $\ce{ROOH -> RO^. + HO^.}$

Name each step: start, turn, end, or a carrier that is caught. Then draw the wheel with (a) and (b), and mark what goes in and what comes out. Last, draw a box with two carriers before step (c) and after it. Why is old oil, with much ROOH in it, in more danger than fresh oil?
:::

::: exercise exr:whl-nine-times {level=1 kind=computation}
A lamp starts a chain that ends in pairs. You take nine times the light. What happens to the rate, to the number of carriers and to the chain length? How much light do you need to bring the first rate down to a half?
:::

::: exercise exr:whl-account-of-iodine {level=1 kind=computation}
Could iodine turn the same wheel? Take the heats of formation at 25 °C in kJ/mol: 106.76 for an iodine atom, 218.00 for a hydrogen atom, 62.42 for iodine gas and 26.50 for hydrogen iodide [@cox1989]. Compute the change of each half of the turn and the sum. How much higher does the first half climb than with bromine (@fig:whl-account)? By which factor does this make the turn rarer at 301 °C, if everything else is equal? What does it say about the simple law of iodine?
:::

::: exercise exr:whl-length-from-rates {level=1 kind=computation}
An invented gas swallows $\qty{2.0e-9}{mol}$ of light in each litre and second, and each portion of light opens one molecule. The product P comes at $\qty{6.0e-7}{mol/(L.s)}$, and one turn makes two P. How long is the chain? How many turns does each carrier make?
:::

## Two ideas at once

::: exercise exr:whl-start-and-end {level=2 kind=derivation}
Look at @eq:whl-1907 at its two ends.

- *(a)* What is left of the law when there is hardly any product?
- *(b)* What is left when there is much more bromide than ten times the bromine? Which order has the bromine now?
- *(c)* There is far more hydrogen than bromine, so near the end only the bromine changes. Show that each half-life is longer than the one before by a factor of $\sqrt{2}$. Does the reaction ever turn round?
:::

::: exercise exr:whl-count-the-starts {level=2 kind=estimation}
An invented chain waits 100 minutes when $\qty{2.0e-5}{mol/L}$ of an inhibitor is in it. After the wait it runs at $\qty{5.0e-7}{mol/(L.s)}$. Look at @fig:whl-waiting: what does the slope of such a line tell? Find the rate of the starts and the chain length. How long is the wait with three times the inhibitor? Then guess and compute how many carriers are born in one second in one drop of 0.05 mL.
:::

::: exercise exr:whl-brake-from-two-pieces {level=2 kind=data}
Take the constant of the brake from two pieces of the first series [@bodenstein1907]. It started with $a$ = 0.5637 of hydrogen and $b$ = 0.2947 of bromine.

| Piece | from $t$, min | to $t$, min | from $x$ | to $x$ |
| --- | --- | --- | --- | --- |
| A | 0 | 14.5 | 0 | 0.0669 |
| B | 79.5 | 99.5 | 0.2093 | 0.2306 |

Use piece A for $k$, as if there were no brake yet. Then find the number that stands in place of the 10 from piece B. (Each $x$ gives two bromide.) How much does your number change if the slope of piece B is wrong by 3 percent? What does this say about the two zeros in the 5.00 of the paper?
:::

::: exercise exr:whl-plastic {level=2 kind=derivation}
A plastic grows by a chain (@fig:whl-problem-plastic-chain). A starter S falls into two radicals with the constant $k_\mathrm{d}$. A radical takes up one small molecule M after the other, each time with $k_\mathrm{p}$, and it stays a radical. Two radicals join and are at rest, with the constant $k_\mathrm{e}$ as in @eq:whl-light-balance. Find the rate at which M is used up. How does it go with the starter? How many M are in one finished molecule? You want molecules that are twice as long, from the same M. What must you do with the starter, and what does it cost?
:::

::: figure fig:whl-problem-plastic-chain {fig=p4-10-problem-plastic-chain width=1}
For @exr:whl-plastic. A starter opens, two chains grow, and two radicals join.
:::

::: exercise exr:whl-one-at-the-wall {level=2 kind=derivation views=true}
Somebody proposes another end for the wheel of 1907. A bromine atom sticks to the glass, one by one, with the rate $k_\mathrm{w}[\mathrm{Br}]$, and waits there until it finds a partner. All other steps stay. Derive the law. Then show the difference in two ways: draw the rate at the start against the bromine for both laws, and draw the ends in a box with 4 and with 8 carriers. Which observations of 1907 speak against the proposal?
:::

::: exercise exr:whl-which-is-dead {level=2 kind=context}
Two closed vessels hold the same invented mixture, and in both nothing happens. In one the starts are missing. In the other there are starts, and an inhibitor catches every carrier. Which of the two is dead, and which is only waiting? Describe two tests that tell them apart, and say what you would see in each. Which one should worry the owner of a store room?
:::

::: exercise exr:whl-fresh-and-old {level=2 kind=context}
A friend pours fresh oil into a half-empty bottle of old oil, "to save it". Use a model. Fresh oil has 1 unit of its antioxidant and uses up 0.02 units in a week. Old oil has none left, and its starts are nine times as many as in fresh oil. How long does fresh oil last by itself? How long does a mixture last that is half fresh and half old? What is your advice?
:::

## A long evening

::: exercise exr:whl-two-partners {level=3 kind=derivation}
In an invented chain a carrier R can take two partners. With $\ce{X2}$ it makes RX and an atom X, with the constant $k_x$. With $\ce{Y2}$ it makes RY and an atom Y, with $k_y$. Both atoms pull a new R out of the molecule RH, so the wheel goes on.

- *(a)* Find the ratio of the two products while there is still much of both partners.
- *(b)* Write the rate of RX as a part of the rate of all turns. Compare its form with @eq:whl-1907. What plays the role of the brake?
- *(c)* Now the atom Y is lazy and cannot pull on RH. What is $\ce{Y2}$ now, and what happens to the whole chain?
:::

::: exercise exr:whl-between-half-and-one {level=3 kind=data}
Light starts an invented chain. The rate was measured for five lamps, in units of the weakest one.

| Light $I$ | 1 | 4 | 16 | 64 | 256 |
| --- | --- | --- | --- | --- | --- |
| Rate $r$ | 4.72 | 16.57 | 49.4 | 124.9 | 282 |

Compute the order in the light between each two neighbours. Then assume that a carrier can end in both ways, by itself and in pairs, $2I = k_\mathrm{w}n + 2k_\mathrm{e}n^2$, and that $r = 10n$. Find $k_\mathrm{w}$ and $k_\mathrm{e}$ from a graph of $I/r$ against $r$. At which light do both ways take the same number of carriers? What would you see with a lamp that is a thousand times weaker than the first?
:::

::: exercise exr:whl-just-wins {level=3 kind=derivation}
What happens exactly at the border? Show from @eq:whl-growth that $n = \sigma t$ for $\varphi \to 0$. Show that for a small $\varphi$ the number leaves this line by the part $\varphi t/2$ at first. After which time can you tell $\varphi$ = +0.01 from $\varphi$ = −0.01, if you can count the carriers to 5 percent? How long does it take to a million carriers for $\varphi$ = 0.1, 0.2 and 1, if one carrier is born in each unit of time? Which is the better warning, the number of the carriers now or the way it changes?
:::

::: exercise exr:whl-critical-line {level=3 kind=derivation}
Take the invented gases A and B of @eq:whl-two-walls. Find the border $\beta(p)$ on which $\varphi$ = 0, and its lowest point. For $\omega$ = 4 and $\tau$ = 1, below which $\beta$ is the gas quiet at every pressure? Find the two borders for $\beta$ = 5. (One of them is a whole number.) Then make the vessel twice as wide, and take $\omega$ = 1 for it. How does the map change, and why is a small vessel not a proof that a large one is quiet?
:::

::: exercise exr:whl-next-in-1907 {level=3 kind=context}
It is the spring of 1907, and the table is finished. You know the law and not the reason. You may ask for one more table. On paper only: which numbers would be in its columns, what would you keep the same, and which two answers could it give? Say for each answer which idea dies. Compare three tables: more kinds of foreign gas, much more bromide, or light in place of heat.
:::
