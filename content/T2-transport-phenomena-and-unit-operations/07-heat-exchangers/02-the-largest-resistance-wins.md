---
title: The largest resistance wins
---

Between the hot milk and the cold milk stands a sheet of steel, thinner than a coin. Yet heat has three gates to pass on its way, and the steel is only one of them.

## Three gates {#sec:hxr-gates}

Heat leaves the hot stream and must first get through the layer of hot fluid that sticks to the wall. Then it goes through the steel. Then it must get through the layer of cold fluid on the other side (@fig:hxr-three-resistances). Each gate takes a part of the step.

::: figure fig:hxr-three-resistances {fig=t2-07-three-resistances width=1}
A cut through one plate. The temperature falls in the film of the hot side, a little in the steel, and again in the film of the cold side. The films are thinner than they are drawn. Computed for 5000 W/(m² K) on both sides.
:::

You have done this sum in @sec:cdc-series. The flux is the whole step divided by the sum of the resistances. In an exchanger we use this sum so often that its inverse has a name.

::: definition def:hxr-overall-coefficient (Overall coefficient) {lean="none: a definition"}
A wall of the thickness $d$ and the conductivity $\lambda$ stands between two fluids with the coefficients $h_1$ and $h_2$. Its **overall coefficient** $U$ is
$$ \frac1U = \frac1{h_1} + \frac d\lambda + \frac1{h_2} , \qquad J_q = U\,\Delta T . $$ {#eq:hxr-overall}
Its unit is W/(m² K). Here $\Delta T$ is the step from one fluid to the other at the same place of the wall.
:::

Read $U$ as follows. For each degree of step, $U$ watts go through each square metre. A clean plate in a dairy has about 5000 W/(m² K) [@tetrapakheat2026]. The double window of @sec:cdc-window has 2.8.

## Where money helps {#sec:hxr-money}

::: example ex:hxr-largest (Which side do you improve?)
A wall of 1 mm of stainless steel stands between two fluids. First both sides have $h = 5000$ W/(m² K), as with fast water. Then one side has only 50, as with air from a fan. What is $U$, and what do you gain when you double one of the numbers?

*Water and water.* The three resistances are $1/5000 = 0.200$, $0.001/16 = 0.063$ and again 0.200 m² K/kW. The sum is 0.463, and so $U = 1/0.463\times1000 = 2160$ W/(m² K).

*Water and air.* The resistances are 0.200, 0.063 and $1/50 = 20$ m² K/kW. The sum is 20.26, and $U = 49.4$ W/(m² K).

*Double the 5000.* A stronger pump makes the 0.200 into 0.100. The sum is 20.16, and $U = 49.6$.

*Double the 50.* A stronger fan makes the 20 into 10. The sum is 10.26, and $U = 97$.

*Look back.* With air on one side, $U$ is the coefficient of the air and nearly nothing else. Work on the water side gains half a percent. The same work on the air side doubles the heat. *Look for the largest resistance before you spend anything.*
:::

::: figure fig:hxr-largest-wins {fig=t2-07-largest-wins width=1}
The overall coefficient against the better of the two films. Each curve has another worse film. When the better film gets better and better, the curve goes flat at the value of the worse one. Computed with 1 mm of steel.
:::

The curves in @fig:hxr-largest-wins all end flat. The flat part is where money is lost. There you improve something that does not matter.

What about the steel? For water on both sides it holds 14 % of the whole resistance. If you make it twice as thick, $U$ falls from 2160 to 1900. That is worth a thought, and this is why the plates are thin. For air on one side the steel holds 0.3 %. There you could take it five times as thick, and nobody would notice.

## Fins {#sec:hxr-fins}

You cannot always make the bad side better. Air stays air. But you can give it more wall. The flux through a square metre stays poor, so offer it ten square metres.

::: figure fig:hxr-fins {fig=t2-07-fins width=1}
A tube with water inside and air outside. Each fin is a road of metal out into the air. The thin sheets give the air ten or more times as much surface as the bare tube.
:::

This is what the thin sheets on the radiator of a car are for (@fig:hxr-fins). Water runs in the tubes, and the tubes carry hundreds of fins. The heat goes from the water through the wall and along the metal of the fins, and then it leaves over a large surface. The fins are always on the side of the air. On the side of the water they would help the wrong gate.

If the fins give ten times the area, then the resistance of the air, counted for one square metre of tube, falls to a tenth. In the example above $U$ goes from 49 to 442 W/(m² K). In truth it is a little less, because the tip of a fin is cooler than its foot.

## A ladder of coefficients {#sec:hxr-ladder}

Now you can guess $U$ for a pair of fluids before you open a table. Ask only which side is worse.

::: figure fig:hxr-ladder-of-u {fig=t2-07-ladder-of-u width=1}
Rounded values of the overall coefficient on a scale of powers of ten. Four of them are for a wall of mild steel [@toolboxoverall2026]. The value for plates is for water or milk on both sides [@tetrapakheat2026]. Real machines differ by a factor of two and more.
:::

With air on both sides $U$ is about 8, and with water on one side it is still only 11. With water on both sides it goes to some hundreds in slow flow, and to thousands between narrow plates (@fig:hxr-ladder-of-u). Steam that turns to water on a wall leaves a thin film that runs off, and so it is a good side to have.

::: check chk:the-largest-resistance-wins
1. A wall has 1000 W/(m² K) on one side and 1000 on the other, and the steel holds back next to nothing. What is $U$? Why is it not 1000 or 2000?
2. A hot liquid flows through a steel tube, and air blows round it. Somebody proposes copper in place of steel. What do you say?
3. On which side of the tubes would you put fins, if oil with $h = 100$ flows outside and water with $h = 4000$ inside?
:::
