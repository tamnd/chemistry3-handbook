---
title: Problems
---

One star is a first step. Two stars need two ideas, or data. Three stars can take an evening, and each of them has a hint in the answers. "Our tank" is the tank of the chapter: a rise of 120 K, a space time of 100 s, a constant of 0.010 for each second at 350 K and a barrier of 80 kJ/mol. All of these are problems for paper, and nothing here is to be tried.

## First steps

::: exercise exr:hys-count-the-crossings {level=1 kind=computation views=true}
Our tank gets three feeds, one after the other: 265 K, 300 K and 325 K. Use the table of @sec:hys-heat-made.

- *(a)* For each feed compute the heat removed at 340, 380 and 420 K. Where is more made than removed?
- *(b)* How many steady states does the tank have with each feed?
- *(c)* Draw the S and the three lines in one sketch.
- *(d)* Draw a tank for each state *that can last* with the feed of 300 K. Put eight molecules into it, A or B, and say with arrows how fast they move.
:::

::: exercise exr:hys-name-the-state {level=1 kind=data}
Somebody has written down five moments of our tank with a feed of 300 K. The readings are invented.

| moment | $T$ in K | $X$ |
| :-- | --: | --: |
| 1 | 301.4 | 0.01 |
| 2 | 360 | 0.68 |
| 3 | 390 | 0.75 |
| 4 | 342.5 | 0.35 |
| 5 | 418.7 | 0.99 |

- *(a)* Which moments fit to the line, $T = 300 + 120X$?
- *(b)* Which of them fit to the clock? The clock gives 0.68 at 360 K and 0.94 at 390 K.
- *(c)* Which moments are steady states? Which of these will still be there tomorrow?
- *(d)* What does the tank do next at moment 3?
:::

::: exercise exr:hys-two-degrees-each-way {level=1 kind=computation}
A tank with a cooled wall has three steady states, P, Q and R. For each one the heats were computed two degrees below and two degrees above. All numbers are in kelvin.

| state | made, below | made, above | removed, below | removed, above |
| :-- | --: | --: | --: | --: |
| P | 20.6 | 23.4 | 18.0 | 26.0 |
| Q | 86.0 | 98.0 | 88.0 | 96.0 |
| R | 179.1 | 180.9 | 176.0 | 184.0 |

- *(a)* Compute the slopes of the heat made and of the heat removed at each state.
- *(b)* Which state cannot last?
- *(c)* The tank stands at Q, and a cold moment takes two degrees away. Where does it end?
- *(d)* In @fig:hys-push-to-the-right the heat removed has the slope 1. Why does it have another one here?
:::

::: exercise exr:hys-candle-and-match {level=1 kind=context}
Look at the photographs of @fig:hys-match-and-wood and @fig:hys-candle. This is a problem for the eyes, and nothing is lit.

- *(a)* What is the feed of a candle, and what does the flame do to it before it burns?
- *(b)* Which of the two, match or candle, comes closer to a *steady* state? Why?
- *(c)* Name the push that brings a candle from one state to the other, and the push that brings it back.
- *(d)* After the gust the air is as quiet as before. Why does the candle not begin again? Use the word *ridge*.
:::

## Two ideas

::: exercise exr:hys-a-colder-feed {level=2 kind=computation}
Our tank gets a feed of 280 K. Work with the table of @sec:hys-heat-made, and use @fig:hys-three-crossings for a first look.

- *(a)* Compute the heat removed at 280, 350, 360, 390 and 400 K.
- *(b)* Between which temperatures do the crossings lie?
- *(c)* Draw straight lines between two columns of the table, and find the middle and the hot state to one degree.
- *(d)* Compute the conversion of the hot state from its temperature.
- *(e)* How far may a hot tank fall now before it goes out, and how far could it fall with a feed of 300 K?
:::

::: exercise exr:hys-read-a-loop {level=2 kind=data}
The feed of another tank was warmed in steps of 5 K and then cooled again. At each step somebody waited until nothing changed. The two rows give the temperature of the tank on the way up and on the way down. The numbers are invented, in kelvin.

<!-- chb:allow H003 one table: a loop of invented readings -->
| feed | 320 | 325 | 330 | 335 | 340 | 345 | 350 |
| :-- | --: | --: | --: | --: | --: | --: | --: |
| up | 321 | 327 | 333 | 340 | 348 | 421 | 427 |
| down | 321 | 398 | 405 | 411 | 416 | 421 | 427 |

- *(a)* Draw the loop. Between which two feeds does the tank light, and between which two does it go out?
- *(b)* At which feeds does its past decide?
- *(c)* The rise of this mixture is 80 K. What is the conversion in the hot state at 345 K?
- *(d)* The operator wants the hot state, and the feed swings by 6 K up and down. A colleague says 330 K, "because there we are in the middle". What do you say?
- *(e)* On the way up, how could you have seen at 340 K that something was coming?
:::

::: exercise exr:hys-twice-the-flow {level=2 kind=computation}
Our tank is hot, with a feed of 300 K. Somebody wants to make twice as much B and turns the pump up to twice the flow.

- *(a)* What is $\tau$ now? Test whether 417.2 K is a steady state. At this temperature $k = \qty{0.838}{s^{-1}}$.
- *(b)* How much more B comes out in each second than before?
- *(c)* The success calls for more. At which flow does the tank go out, compared with the flow of the chapter? How much B does it make shortly before?
- *(d)* After it has gone out, somebody quickly turns the pump back to the old flow. What happens?
:::

::: exercise exr:hys-cold-morning {level=2 kind=estimation}
Our tank runs hot with a feed of 290 K. The feed comes from a pipe outside, and in the night it gets colder. @fig:hys-problem-cold-morning shows two nights.

::: figure fig:hys-problem-cold-morning {fig=t6-05-problem-cold-morning width=1}
Feed and tank from six in the evening until six in the evening. In the first night the feed falls to 274 K, in the second to 267 K.
:::

- *(a)* When does the tank go out in the second night, and at which feed?
- *(b)* At ten in the morning the feed has 290 K again. Why does the tank not come back?
- *(c)* By how many degrees would somebody have had to warm the feed in the night to save the tank? By how many must one warm it at noon to light the tank with the feed?
- *(d)* The feed takes 4 kJ for each kelvin and each litre, and it flows with 1 litre in a second. How much power is it in both cases?
- *(e)* What do you propose for the next winter?
:::

::: exercise exr:hys-cooled-wall {level=2 kind=computation views=true}
Our tank gets a cooled wall. Feed and wall have 300 K, and $w = 0.25$.

- *(a)* Write down the heat removed. What is its slope?
- *(b)* Test the three states 301.1 K, 352.3 K and 390.9 K. The S has 1.4 K, 65.4 K and 113.6 K there.
- *(c)* Draw the lines with and without the wall over the same S. Which states moved towards each other?
- *(d)* Draw the tank as a picture for the hot state, with three arrows for the heat: made, taken by the stream, taken by the wall. Let the widths of the arrows fit.
- *(e)* The S is nowhere steeper than 2.4. From which $w$ on can you be sure, for *any* feed, that there is only one state?
:::

::: exercise exr:hys-it-ran-yesterday {level=2 kind=context}
On a morning a tank is cold. The person who had the night says: "I changed nothing. It ran yesterday with the same settings, so the thermometer must be broken."

- *(a)* The sentence has three claims. Which of them can be true? Which conclusion is wrong?
- *(b)* Name three things that could have happened in the night and left no trace in the settings.
- *(c)* What should the book beside the tank record besides the settings?
- *(d)* Somebody proposes: "Then we warm the feed quickly until it runs again." Why is this a question for the people of Chapter 6, and not for a quick hand?
:::

::: exercise exr:hys-ten-steps {level=2 kind=computation views=true}
Our tank stands in its hot state, 418.7 K and 0.989. Suddenly the feed has only 250 K. Use the rule and the table of $p$ from @lab:hys-a-start-in-steps. The new temperature after the feed is now $0.8\,T + 50$.

- *(a)* Do ten steps. Read $p$ between the columns.
- *(b)* Draw the ten points into the map. On which line do they run at the end?
- *(c)* Draw the tank at the start, after five steps and after ten steps, each with eight molecules.
- *(d)* For the first six steps the conversion stays above 0.9. Would a meter for the *conversion* have warned you? Would a thermometer?
- *(e)* The feed comes back to 300 K after some steps. The computer says that the tank recovers after eight steps, and that it goes out after nine. Where do these two points lie on @fig:hys-watersheds?
:::

## An evening each

::: exercise exr:hys-push-and-come-back {level=3 kind=derivation}
How *fast* does a tank come back, or run away? Our tank keeps its heat, and we stay on its adiabatic line. Then $T - T_0 = X\,\Delta T_\mathrm{ad}$ holds at each moment.

- *(a)* Show that the second equation of @eq:hys-arrows becomes one equation with $T$ only:
$$ \tau\,\frac{\mathrm{d}T}{\mathrm{d}t} = k\tau\,\big(T_0 + \Delta T_\mathrm{ad} - T\big) - (T - T_0) . $$
- *(b)* The tank is a small step $x$ away from a steady state. Show that $\tau\,\mathrm{d}x/\mathrm{d}t = (1 + k\tau)(S - 1)\,x$, where $S$ is the slope of @eq:hys-slope-made.
- *(c)* So why is the slope test enough for this tank?
- *(d)* In which time does a small step double at the middle state? There $k\tau = 0.549$ and $S = 2.25$.
- *(e)* In which time does it shrink to $1/e$ at the cold and at the hot state? There $k\tau$ is 0.0119 and 91, and $S$ is 0.148 and 0.071. What is so quick about the hot tank?
:::

::: exercise exr:hys-one-state-for-any-feed {level=3 kind=derivation}
When can a tank never jump, whatever feed it gets?

- *(a)* The feed that belongs to a steady state at $T$ is $T_0 = T - \Delta T_\mathrm{ad}X(T)$. Draw this function for our tank, with $T$ to the right. What do its hill and its valley mean?
- *(b)* Show that the tank has one state for each feed if the slope of the S is below 1 everywhere.
- *(c)* How large can $X(1-X)$ be? Show that the tank cannot jump if
$$ \Delta T_\mathrm{ad} < \frac{4RT_0^2}{E_\mathrm{a}} $$
for the coldest feed that it ever gets.
- *(d)* Compute this limit for 300 K and 80 kJ/mol. For our tank the computer finds that the jumps end at a rise of 50.6 K. Is the rule wrong?
- *(e)* What does the rule say to somebody who may choose how much solvent goes into the feed?
:::

::: exercise exr:hys-two-tanks {level=3 kind=derivation}
Two tanks stand in a row, each like ours, with $\tau = \qty{100}{s}$. The first one gets the feed of 300 K, and the second one gets the outlet of the first. No heat is lost.

- *(a)* Show that the second tank has $X_2 = (X_1 + k_2\tau)/(1 + k_2\tau)$, and that its point lies on the same adiabatic line as that of the first tank.
- *(b)* The first tank is cold. Sketch both heats of the second tank against $T_2$. How many states can it have?
- *(c)* The first tank is hot. Show that the second one has one state only, and find its temperature.
- *(d)* The computer finds 303.1, 341.8 and 418.7 K for the second tank behind a cold one. It finds 419.2 K behind a tank in the middle state, and 420.0 K behind a hot one. How many states has the row, and how many of them can last?
- *(e)* Somebody lights only the second tank. Does the first one follow?
:::

::: exercise exr:hys-lit-grain {level=3 kind=context}
In Chapter 10 a single grain in a gas of 510 K can be cold or lit (@fig:coa-lit-in-a-cool-gas).

- *(a)* Match the parts: what takes the place of the feed, of the flow and of the stirred tank?
- *(b)* Why does the heat made bend over to a level there? Is it the same reason as in our tank?
- *(c)* A bed holds ten thousand such grains, and the gas has 510 K everywhere at first. Somebody lights one grain in the middle. What can happen to its neighbours downstream?
- *(d)* The thermometer stands in the gas and shows 512 K. Does it tell you how many grains are lit?
:::
