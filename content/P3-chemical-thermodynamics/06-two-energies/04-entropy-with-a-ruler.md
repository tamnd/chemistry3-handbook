---
title: Entropy With a Ruler
---

## Two orders, one number {#sec:gib-two-orders}

Squeeze a cup of water with 100 bar and keep it at 25 °C. Does its entropy go up or down, and by how much? No instrument reads entropy. You could catch the heat that comes out, but it is only 14 J for a mole, and 100 bar are hard to hold in a calorimeter. There is a better way, and it needs no heat at all.

Think of a hill. Its slope to the north changes when you take a step to the east. Its slope to the east changes when you take a step to the north. The two changes are equal, on every smooth hill (@thm:var-schwarz). @fig:gib-two-orders-one-number shows why: both are made of the same four heights.

::: figure fig:gib-two-orders-one-number {fig=p3-06-two-orders-one-number width=1}
Four corners of a small tile on a hill. "The slope along one edge, minus the slope along the opposite edge" gives the same sum of heights for both pairs of edges.
:::

Now the hill is $G$, with $T$ to the east and $p$ to the north. By @eq:gib-slopes its slopes have names: $-S$ along $T$ and $V$ along $p$. So the rule says something about entropy and volume that nobody would guess.

::: derivation der:gib-maxwell (A relation of Maxwell)
The slope of $G$ with $T$ is $-S$. Its change with $p$ is $-(\partial S/\partial p)_T$.

The slope of $G$ with $p$ is $V$. Its change with $T$ is $(\partial V/\partial T)_p$.

$G$ is a function of state, so the order does not matter, and the two are equal:
$$ \left(\frac{\partial S}{\partial p}\right)_T = -\left(\frac{\partial V}{\partial T}\right)_p. $$ {#eq:gib-maxwell-g}
The same steps with $A$ give
$$ \left(\frac{\partial S}{\partial V}\right)_T = \left(\frac{\partial p}{\partial T}\right)_V. $$ {#eq:gib-maxwell-a}
:::

::: lean der:gib-maxwell
**A computer checked this.** Lean checked @eq:gib-maxwell-g and @eq:gib-maxwell-a. It assumed that $G$ and $A$ are functions of state with the slopes in @eq:gib-slopes, and that these slopes change smoothly at the state. At a line where the substance boils the volume jumps, and there the relation says nothing.
:::

An equation of this kind is a **Maxwell relation**. There are four, one for each energy, and @fig:gib-four-relations lists them. Look at the first two rows. On the left stands an entropy, and nobody can measure it directly. On the right stands something that a ruler, a pressure gauge and a thermometer can do. In words: *what swells when it gets warm loses entropy when it is squeezed.*

::: figure fig:gib-four-relations {fig=p3-06-four-relations width=1}
The four relations and the instruments for each side. The first two rows are the useful ones.
:::

Do we know this from anywhere else? Take an ideal gas. Its pressure is $nRT/V$, so $(\partial p/\partial T)_V = nR/V$. By @eq:gib-maxwell-a this is also how fast the entropy grows with the volume. Add it up from $V_1$ to $V_2$, and out comes $nR\ln(V_2/V_1)$, the result @eq:one-gas-entropy of Chapter 4. There it took a piston, a bath and a slow path. Here it took the gas law and one line.

## Water under pressure {#sec:gib-water-squeezed}

::: example ex:gib-water-maxwell (Squeezed water)
**The border** runs around one mole of liquid water in a bath of 25 °C. The pressure goes from 1 to 100 bar.

**From the volume.** One mole has 18.07 cm³, and it swells by the part $2.6\times10^{-4}$ for each kelvin [@nistfluid2026]. So
$$ \left(\frac{\partial V}{\partial T}\right)_p = \qty{18.07}{}\times\qty{2.6e-4}{} = \qty{4.7e-3}{cm^3/K}. $$
The slope hardly changes up to 100 bar. A pressure of 1 Pa times 1 m³ is 1 J, so 1 bar times 1 cm³ is 0.1 J. For the 99 bar
$$ \Delta S = -\qty{4.7e-3}{}\times99\times\qty{0.1}{} = \qty{-0.047}{J/K}. $$

**From the table.** The steam table of NIST lists the entropy itself. It falls by 0.0469 J/K. The volumes have told the truth.

**The heat** that goes to the bath is $298.15\times0.0469 = 14.0$ J.
:::

@fig:gib-ruler-for-entropy does the same for all temperatures from 2 to 60 °C. Warm water swells faster than cool water, so it also loses more entropy under pressure.

::: figure fig:gib-ruler-for-entropy {fig=p3-06-ruler-for-entropy width=1 interactive=ruler-for-entropy}
Left: the volume of one mole of water at two pressures. Right: the entropy that water loses from 1 to 100 bar. The line comes from the slopes on the left, the dots are the entropies of the table.
:::

At one place the line crosses the zero. Water has its smallest volume at 4 °C. Below this temperature it shrinks when it gets warmer, so the sign turns, and squeezed water *gains* entropy. At 2 °C the gain from 1 to 100 bar is 0.0028 J/K for a mole. That is small, but it says something about the inside. Cold water still has many places where each molecule holds four others at the corners of a tetrahedron, as in ice, and this order takes much room. Pressure breaks some of it down. The volume falls and the order falls with it. @fig:gib-water-below-four has the numbers.

::: figure fig:gib-water-below-four {fig=p3-06-water-below-four width=1}
The first degrees, enlarged. Up to 4 °C the volume at 1 bar falls with the temperature. Pressed water gains entropy up to 3 °C only, because water under pressure has its smallest volume at a lower temperature.
:::

::: example ex:gib-heated-shut-bottle (A full bottle again)
Volume F1 found that the pressure of water that cannot swell goes up by 5.7 bar for each kelvin at 25 °C (@ex:var-bottle). With @eq:gib-maxwell-a this number has a second meaning.

**The border** runs around one mole of water at 25 °C. Press it slowly together by one part in a thousand, that is by 0.0181 cm³. Its entropy changes by
$$ \Delta S = \qty{5.7}{bar/K}\times\qty{-0.0181}{cm^3}\times\qty{0.1}{J/(bar\,cm^3)} = \qty{-0.0103}{J/K}. $$
**Second way.** To press water by one part in a thousand takes 22 bar (@sec:var-alpha-kappa). With the slope of the last example, $-4.7\times10^{-3}\times22\times0.1 = -0.0103$ J/K. A number about a hot bottle and a number about swelling meet in one entropy.
:::

## Rubber: the other way round {#sec:gib-rubber}

Now the question of the opening page. A piece of rubber has a pull $f$ and a length $L$, where a gas has a pressure and a volume. The pull works in the opposite sense: a gas pushes outward, rubber pulls inward. So the work that goes *into* the rubber is $+f\,\mathrm{d}L$. The volume hardly changes, and we leave it out. The energy that falls at constant $T$ and $f$ is $U - TS - fL$, and its two slopes give

$$ \left(\frac{\partial S}{\partial f}\right)_T = \left(\frac{\partial L}{\partial T}\right)_f. $$ {#eq:gib-maxwell-rubber}

On the right stands the question of the opening page: a fixed weight, a rubber that gets warmer, and a length. On the left stands a question about entropy: what happens to it when you pull harder?

@fig:gib-rubber-chains answers the left side. Rubber is made of long chains. A coiled chain has many shapes, and a stretched one has few. So the entropy falls when the pull grows, and then the length must fall when the temperature grows. Warm rubber gets *shorter*. The weight goes up, as @fig:gib-rubber-warm-and-cold shows. If you wrote this down on the first page, you were right. If you said "it goes down, because warm things grow", you know wires and rails. In @fig:gib-metal-wire-is-other a wire and the rubber stand side by side.

::: figure fig:gib-rubber-chains {fig=p3-06-rubber-chains width=1}
The chains of rubber, tied to each other here and there. Without a pull they are coiled in countless ways. Stretched, they have fewer ways left.
:::

::: figure fig:gib-rubber-warm-and-cold {fig=p3-06-rubber-warm-and-cold width=0.85}
A drawing, and no lab: rubber with a fixed weight, cold and warm. The lengths have the ratio that Joule found between 1 °C and 50 °C with his largest weight.
:::

James Joule did the measurement in 1859 [@joule1884, p. 436]. A piece of vulcanized rubber hung in water with weights below it. Two pins in it stood 4 inches apart when nothing pulled. With the pull of 42 pounds they were 8.70 inches apart at 1.1 °C and 8.02 inches at 50 °C. With 7 pounds the piece got shorter too, but far less.

::: figure fig:gib-metal-wire-is-other {fig=p3-06-metal-wire-is-other width=1}
Joule's rubber under six pulls. Each line falls, and the harder the pull, the steeper the fall. A steel wire under a pull would climb by six parts in ten thousand on the same way, less than the breadth of its line.
:::

There is more in his paper. He also stretched the same piece quickly, with a thermocouple inside, and it got warmer: by 0.137 °C with 42 pounds [@joule1884, p. 434]. The first experiment has a ruler and no heat. The second has heat and no ruler. The relation says that they must agree.

::: example ex:gib-joule-rubber (A real test of a Maxwell relation)
**The border** runs around the rubber between the two pins. Its mass was 31.4 g, and Joule found that it takes 1.74 J to warm 1 g by 1 °C. That makes 54.5 J/K.

**From the ruler.** The slopes of the six lines, in thousandths of an inch for each degree, are $-1.3$, $-1.7$, $-2.6$, $-6.5$, $-11.0$ and $-13.9$ for 7, 14, 21, 28, 35 and 42 pounds. By @eq:gib-maxwell-rubber the entropy falls by the area under these slopes. From 14 to 42 pounds, in steps of 7,
$$ -7\times(\qty{0.85}{}+\qty{2.6}{}+\qty{6.5}{}+\qty{11.0}{}+\qty{6.95}{})\times10^{-3} = -\qty{0.195}{}, $$
in pounds times inches for each kelvin. A pound times an inch is 0.113 J, so $\Delta S = \qty{-0.0220}{J/K}$. At 7.8 °C, slowly and in a bath, the rubber would give away $280.95\times0.0220 = 6.2$ J.

**From the thermometer.** Joule was quick, so the 6.2 J stayed in the rubber and warmed it: $6.2/54.5 = 0.11$ °C. He read 0.138 °C between 14 and 42 pounds.
:::

A ruler foresees 0.11 °C, and a thermocouple finds 0.14. The sign is right, the size is right, and a fifth is missing. For rubber that creeps while you look at it, this is a fair result. And unlike a steam table, these are two separate experiments. William Thomson, the later Lord Kelvin, had told Joule in advance what the ruler would show.

::: example ex:gib-rubber (The ideal rubber)
A model takes only the shapes of the chains into account and no energy between them. It gives a pull of
$$ f = C\,T\left(\lambda - \frac{1}{\lambda^2}\right), $$ {#eq:gib-ideal-rubber}
where $\lambda$ is the length over the length without a pull, and $C$ belongs to the piece. We take it as given; volume P9 derives it. The pull is proportional to $T$, as the pressure of a gas is.

**The test.** For Joule's 42 pounds at 1.1 °C, $\lambda = 8.698/4 = 2.175$ and the bracket is $2.175 - 0.211 = 1.964$. At 50 °C the bracket must be $1.964\times274.25/323.15 = 1.667$, and this belongs to a $\lambda$ of 1.93. So the pins should come down to 7.7 inches. Joule read 8.02.
:::

The model says "shorter by 1.0 inch" and nature says "by 0.7 inch". It has the reason right, and it leaves out that real chains also attract each other, and that a warm solid swells a little.

::: check chk:gib-ruler
1. @fig:gib-check-which-relation has three questions about entropy. Which instrument answers each?
2. Does the entropy of a gas rise or fall under pressure at constant temperature? Say it with @eq:gib-maxwell-g.
3. A substance neither swells nor shrinks at some temperature. What does a little more pressure do to its entropy there?
4. Stretched rubber is let go quickly. Does it get warmer or colder?
:::

::: figure fig:gib-check-which-relation {fig=p3-06-check-which-relation width=0.85}
Three questions and four instruments, for the check above.
:::
