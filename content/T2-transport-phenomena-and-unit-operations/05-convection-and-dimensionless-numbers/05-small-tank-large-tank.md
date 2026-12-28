---
title: Small tank, large tank
---

A recipe works in a jar on the table. Now somebody builds the same jar ten times as wide and ten times as high. Which setting of the stirrer is "the same"?

## Three rules for a stirred tank {#sec:cnv-stirred-tank}

Take a round tank with a stirrer in its middle. The stirrer has the diameter $D_\mathrm s$ and makes $N$ turns in a second. How much power does it need? Count: power, $\rho$, $\eta$, $N$ and $D_\mathrm s$ are five quantities, and kg, m and s are three units. So there are two pure numbers. The one is a Reynolds number, $\rho N D_\mathrm s^2/\eta$. The other is the *power number*
$$ N_\mathrm p = \frac{P}{\rho N^3 D_\mathrm s^5} . $$ {#eq:cnv-power-number}

In the wild flow of a tank with baffles, which are flat strips along the wall, $N_\mathrm p$ no longer depends on the Reynolds number. For a common stirrer with flat blades it is about 5, our round number. This gives the first rule. With a fixed shape the volume grows with $D_\mathrm s^3$, so the power for each litre grows with $N^3D_\mathrm s^2$.

The second rule is about the tip of a blade. Its speed is $\pi N D_\mathrm s$.

The third rule is about time. The *mixing time* $t_\mathrm m$ is the time after which a drop of dye is spread through the tank to 95 percent. Measurements in tanks with baffles, as high as they are wide, lie near this correlation [@bagmark2024]:
$$ N\,t_\mathrm m = \frac{\qty{5.2}{}}{N_\mathrm p^{1/3}}\left(\frac{T}{D_\mathrm s}\right)^2 . $$ {#eq:cnv-mixing-time}
Here $T$ is the width of the tank and no temperature. The right side has only pure numbers. So for one shape a tank is mixed after a fixed *number of turns*, whatever its size. In a test of the thesis from which we took the formula, it gave 3.7 s where the measurement gave 3.4 s, and 7.5 s where it gave 7.1 s.

This mixing time is not the mean time in a tank of Volume T1. That one says how long a parcel stays. This one says how long it takes until nobody can tell where it came in.

## You can keep only one thing {#sec:cnv-what-stays}

Now make each length ten times as long. You have one knob, $N$. Which of the numbers will you keep?

::: example ex:cnv-ten-times (Ten times the length, three choices)
The small tank has 1.0 L. It is 10.8 cm wide, and its stirrer has 3.6 cm and 10 turns in a second. The three rules give 0.31 W, a tip speed of 1.1 m/s and a mixing time of 2.7 s.

*The same power for each litre.* $N^3D_\mathrm s^2$ stays, so $N$ goes with $10^{-2/3}$ = 0.22. The stirrer makes 2.2 turns in a second. The tip runs 10 × 0.22 = 2.2 times as fast. The mixing takes 1/0.22 = 4.6 times as long, 13 s.

*The same tip speed.* $N$ is a tenth. The power for each litre goes with $0.1^3\times10^2$, a tenth. The mixing takes 10 times as long, 27 s.

*The same Reynolds number.* $ND_\mathrm s^2$ stays, so $N$ is a hundredth. The power for each litre is $0.01^3\times10^2$, a ten thousandth. The mixing takes 100 times as long, nearly 5 minutes.

*Look back.* This is the answer to the question of the first page. The third choice surprises many. The Reynolds number tells the *kind* of flow, and in the large tank it is large in any case. To keep it is of no use here.
:::

::: figure fig:cnv-seven-lines-of-growth {fig=t2-05-seven-lines-of-growth width=1}
What happens to seven quantities when each length grows ten times and the power for each litre stays. The axis goes in powers of ten. One line stays at 1, because we chose it.
:::

What if you want the same mixing *time*? Then $N$ must stay, and the power for each litre is 100 times as large. The small tank had 0.31 W. The large one would need 31 kW, as much as fifteen electric kettles. Nobody pays for that, and the blades would run with 11 m/s (@fig:cnv-choose-what-stays).

::: figure fig:cnv-choose-what-stays {fig=t2-05-choose-what-stays width=1 interactive=cnv-choose-what-stays}
Four choices for the same step from 1 L to 1000 L. Each group of bars has a one where the choice is. Computed with the three rules. On screen you choose what stays and how much larger the tank gets.
:::

## The wall falls behind {#sec:cnv-wall-falls-behind}

Two things grow by themselves, with no stirrer at all. The volume grows with the cube of the length and the wall with the square. So the wall for each litre falls with one over the length (@fig:cnv-cooling-jacket-loses).

::: figure fig:cnv-cooling-jacket-loses {fig=t2-05-cooling-jacket-loses width=1}
The wall for each litre against the volume, for tanks that are as high as they are wide. The two dots are the tanks of the first page. The number beside each dot is the difference in temperature that is needed to carry off 10 W for each litre, with $h$ = 500 W/(m² K).
:::

Take a mixture that gives off 10 W for each litre. In the 1 L tank the wall must pass 217 W/m². With 500 W/(m² K) this needs 0.4 °C. In the 1000 L tank it is 2170 W/m² and 4.3 °C. For 100 W in each litre it would be 43 °C. So a mixture that stays cool on the table can get hot in a hall, with the same recipe. For this reason nobody makes a larger amount of a mixture that warms itself on their own, at home or in a school. What this means for a reaction that gets faster when it gets warmer is the subject of Volumes T6 and T8. It is one of the reasons why nobody goes from the jar to the plant in one step.

Now the soup. The large pot needs ten times the flux through each square centimetre. With $h$ = 2000 W/(m² K) the bottom of the small pot is 30 °C warmer than the soup. In the large pot it would be 300 °C, if the soup did not boil and burn first. The cook has three ways out. The flame gets smaller and the soup needs ten times as long. Or the heat comes from more wall, with a coil of pipes in the pot. Or the soup itself flows through a pipe with a thin film. The last way is a heat exchanger, and Chapter 7 has it.

## The last step belongs to the molecules {#sec:cnv-last-step}

The mixing time says when the *large* differences are gone. Is it then mixed for a molecule? The stirrer makes eddies as large as its blades. They break into smaller ones, and these into smaller ones still. The chain ends when viscosity evens the eddies out. A count of quantities gives the size of the smallest eddies. It depends on $\eta/\rho$ in m²/s and on the power for each kilogram $\varepsilon$ in W/kg, which is m²/s³. From these two there is one way to make a length:
$$ \ell_\mathrm{end} = \left(\frac{(\eta/\rho)^3}{\varepsilon}\right)^{1/4} . $$ {#eq:cnv-smallest-eddy}

::: figure fig:cnv-eddies-to-molecules {fig=t2-05-eddies-to-molecules width=1}
From the blade to the molecule. Large eddies carry, small eddies fold, and below the smallest eddy only the coin of Chapter 1 works.
:::

With 0.31 W/kg it is 0.04 mm. Sugar crosses this in about 2 s by the clock of Chapter 1, and the last folds make it faster. Now look at the large tank. With the same power for each litre $\varepsilon$ is the same, so the smallest eddies have the *same size*. The last step takes the same time in both tanks. What got longer is the way through the tank.

This is the best single sentence on the growth of a tank: *what happens in small places stays, when the power for each litre stays; what must go the whole way gets longer.*

## A small test that tells the truth {#sec:cnv-test-that-tells}

A chemist wants to know whether a recipe will work in 1000 L. The mixing will take 13 s there. In the jar on the table it takes 3 s, so the jar says "all is well". But the jar can lie. The trick is to stir the *jar* badly on purpose, until its mixing time is 13 s too (@fig:cnv-test-that-tells).

::: figure fig:cnv-test-that-tells {fig=t2-05-test-that-tells width=1}
Three tanks. The left one is stirred well and tells nothing about the plant. The middle one is stirred slowly, so that its mixing time is that of the large tank. If the recipe fails in the middle one, it will fail in the right one.
:::

By @eq:cnv-mixing-time the jar needs 2.2 turns in a second for this and not 10. If the product comes out the same, mixing does not matter for this recipe. If it gets worse, you know it before anybody has built a tank. A good small test is not a small copy of the large machine. It keeps the one thing that matters, and it lets the other things go.

So first find out *what* matters. Is it the time to mix, the wall for each litre, the size of the smallest eddies, or the tip that can cut a crystal? You find it in the way of this volume. Write down the times, look for the slowest step, and keep that one.

::: check chk:small-tank-large-tank
1. A tank grows from 1 L to 8 L with the same shape. By which factors do its length, its wall and its wall for each litre change?
2. You keep the tip speed in this step. What happens to the mixing time?
3. A reaction in a tank needs three hours, and the mixing takes 13 s. Must you worry about the mixing?
4. Why does a person who only keeps the Reynolds number get a badly mixed large tank?
:::
