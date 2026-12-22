---
title: The spring of the air
---

Take a small syringe without a needle. Pull in 10 mL of air, and close the tip with a finger. Use only air. Now press the plunger. It gives way, and then it holds against you. Let go, and it jumps back. The air in the syringe acts like a spring.

It is a strange spring. The first few millilitres are easy. Then each millilitre costs more than the last one. Our syringe is 14.5 mm wide inside. If its plunger slides without friction, a push of 16.5 N, the weight of 1.7 kg, brings the air from 10 mL to 5 mL. What does the same push do when you add it once more? It moves the plunger by only 1.7 mL, to 3.3 mL. A third one brings it to 2.5 mL. Is that what you said in the prediction?

## Two pushes on one plunger

What pushes on the plunger before you touch it? The air in the syringe pushes it out. The plunger does not move, so something pushes it in with the same force. That is the air of the room.

Air is a crowd of molecules that fly in all directions. Many of them hit the plunger in each second, and each hit is a tiny push. Together they make a steady one. The **gas pressure** is the push of the gas on a wall, divided by the area of the wall. Its unit is the pascal, and 1 Pa is 1 N on each square metre. The air of the room has about 100 kPa. That makes 16.5 N on our small plunger, on each of its two sides. You notice nothing, because the two pushes cancel.

Now read the numbers again. At 5 mL your hand adds 16.5 N to the 16.5 N of the room. The air inside has to hold both, so its pressure is 200 kPa. The room has halved, and the pressure has doubled. @fig:gas-three-views-syringe shows both states.

::: figure fig:gas-three-views-syringe {fig=p1-13-three-views-syringe width=1}
The same air before and after the push. No molecule came in or went out, and none of them became smaller. They have half the room. Calculated for a plunger without friction.
:::

With this you can redo the prediction. Two pushes of 16.5 N and the one of the room are three times 16.5 N. The pressure is three times the first one, and the volume is a third of 10 mL. If you said 2.5 mL, you counted your hand and forgot the room. @fig:gas-pushes-on-the-plunger counts both.

::: figure fig:gas-pushes-on-the-plunger {fig=p1-13-pushes-on-the-plunger width=1}
The same syringe with no push of the hand, and with one, two and three pushes of 16.5 N. The room always presses too. The volume follows the number of all the blocks. Calculated for a plunger without friction.
:::

But why should half the room mean twice the pressure, and not three times, or a bit more than twice? The picture of the crowd gives a hint. In half the room the molecules stand twice as close, so twice as many should hit each piece of the wall in a second. That is a guess. It leaves out that the molecules might get in each other's way. Before you trust it, you want numbers.

## A bent tube on the stairs

The numbers are more than 350 years old. In 1662 Robert Boyle had a glass tube bent like the letter J, with a short closed leg and a long open one. Mercury in the bend shut the air into the short leg. The tube was too tall for a room, so it stood on a pair of stairs. Two people worked together. One stood at the top and poured in more mercury, a little at a time. The other watched the short leg below and told him when to stop [@boyle1662, pp. 59 to 61]. @fig:gas-boyle-tube shows three moments.

::: figure fig:gas-boyle-tube {fig=p1-13-boyle-tube width=1}
The tube of 1662, with the heights to scale and the legs drawn too wide. The air in the short leg is measured in spaces of a quarter of an inch. The mercury in the long leg stands higher by the number beside the arrow. One inch is 25.4 mm. Drawn from the table and the text [@boyle1662, pp. 59 to 61]; the shape is our own.
:::

Do not do this at home. Nobody should breathe the vapour of mercury, and a glass tube with 2 m of it can break. An earlier tube of Boyle did. For this one he set the bent part in a wooden box, to catch the mercury. You have his numbers, so nobody needs to pour again.

How does a height become a pressure? The mercury in the long leg stands above the level in the short leg. This extra column presses on the air with its weight. A column that is twice as high presses twice as hard, so the height itself can measure the pressure. One inch of mercury is 3.386 kPa. On top of the column lies the air of the room, which on that day could hold $29\tfrac{2}{16}$ inches of mercury, or 98.6 kPa. The whole pressure on the closed air is the sum of the two. @fig:gas-boyle-table shows how his table does this.

::: figure fig:gas-boyle-table {fig=p1-13-boyle-table width=1}
Seven of the 25 rows of the table, typed again [@boyle1662, p. 60]. Read a row from left to right: the room of the air, the height of the mercury, the air of the room, and their sum. Column E has the pressure that the rule asks for.
:::

::: experiment xp:gas-boyle (Air under a column of mercury)
Boyle measured the volume of a closed amount of air at 25 pressures, from 98.6 kPa to 398 kPa. The volume went from 48 spaces to 12 [@boyle1662, p. 60]. The product of pressure and volume has the mean 1408 in his units, inches of mercury times spaces. The 25 products lie between 1396 and 1415, and their standard deviation is 0.35 percent.
:::

Go from 48 spaces to 24 in the table. The pressure goes from $29\tfrac{2}{16}$ to $58\tfrac{13}{16}$ inches, and twice the first number is $58\tfrac{4}{16}$. Go on to 12 spaces, a quarter of the room. The pressure is $117\tfrac{9}{16}$ inches, and four times the first number is $116\tfrac{8}{16}$. The guess of the crowd holds, to about one percent.

## Pressure times volume

Two numbers that change so that one doubles when the other halves have a product that stays the same. This is the whole law.

::: law law:gas-boyle (Boyle's law) {evidence=xp:gas-boyle lean="none: an empirical law"}
For a fixed amount of gas at a fixed temperature, the pressure times the volume keeps its value:
$$ p_1V_1 = p_2V_2. $$ {#eq:gas-boyle}
:::

A law about a product is hard to see in a curve. Look at the left graph of @fig:gas-boyle-three-graphs. The points fall along a curve, but many curves fall. So we ask for a straight line. If $pV$ has the fixed value $C$, then $p = C \cdot \frac{1}{V}$. The pressure against $1/V$ is then a straight line through zero. In the middle graph it is one. The line that fits best meets the axis at 0.19 inches, with an uncertainty of 0.12. Beside pressures of 29 to 118 inches this is close to nothing.

::: figure fig:gas-boyle-three-graphs {fig=p1-13-boyle-three-graphs width=1}
The 25 measured points of 1662 in three graphs. Left: the curve is $p = 1408/V$. Middle: the line is a fit. Right: each product, divided by the mean of all of them. The last axis goes only from 0.96 to 1.04, so that you see the scatter.
:::

The right graph is the strictest of the three. It shows the points around the mean, and none is off by more than 0.9 percent. Is that good? At 12 spaces the air is 3 inches high. An error of a tenth of a space, less than a millimetre, already gives 0.8 percent. So the misses are as large as you expect from a person with a paper scale. Boyle says the same of his table. He puts them down to a lack of exactness that such an experiment can hardly avoid [@boyle1662, p. 62].

::: example ex:gas-boyle (What should the mercury show?)
At the start the air fills 48 spaces at the pressure $p_1 = \qty{98.6}{kPa}$. Boyle presses it to 24 spaces, half of the room, so $V_1 = 2V_2$. The law gives
$$ p_2 = 2\,p_1 = \qty{197.2}{kPa}. $$
He read \qty{199.2}{kPa}, which is 1.0 percent more. The volume may have any unit here, also spaces of a paper scale, because only the ratio of the two volumes counts.
:::

## What a tyre gauge does not tell you

The law speaks of the whole pressure. A gauge on a tyre does not. It shows how much the pressure inside is *above* the air of the room.

::: pitfall pit:gas-gauge (Zero on the gauge is not zero pressure)
A flat tyre shows 0 on the gauge, and the air in it still has 100 kPa. When the gauge says 400 kPa, the air inside has 500 kPa. Put the whole pressure into $pV$. With the number of the gauge you would find that a flat tyre holds no air at all. The upper part of @fig:gas-two-zeros has both scales.
:::

::: example ex:gas-pump (How far must the pump go?)
A bicycle pump takes in $V_1 = \qty{100}{mL}$ of air at $p_1 = \qty{100}{kPa}$. The gauge of the tyre says 400 kPa, so the air in it has $p_2 = \qty{500}{kPa}$. The valve opens when the air in the pump has the same pressure. Its volume is then
$$ V_2 = \frac{p_1V_1}{p_2} = \qty{20}{mL}. $$
You push four fifths of the way, and until then no air goes into the tyre. If you use the 400 kPa of the gauge, you get 25 mL, and that is wrong.
:::

::: figure fig:gas-two-zeros {fig=p1-13-two-zeros width=1}
Above: one tyre and two scales. The gauge has its zero where the whole pressure is 100 kPa. Below: the pump of the example. Its air goes from 100 mL to 20 mL before the valve opens. Calculated for a slow push.
:::

Try it with a real pump, and you may feel that its end gets warm. Then the law has lost one of its conditions. A quick push heats the air, and warm air needs more pressure for the same volume. The valve opens earlier, before the piston has reached 20 mL. Boyle poured slowly, and the glass and the room kept the air at one temperature. He also held a candle to the closed leg, and saw the air stretch. He stopped only for fear that the glass would break.

So the law has conditions, and you can now name them. No gas may leak in or out. The temperature must stay the same. And the pressure must not be too high: at some hundreds of times the pressure of the room, the product $pV$ no longer keeps its value. The last section of this chapter shows how, and why.

Nothing in the law says *which* gas it is, how much of it, or how warm. That is odd, and it is the next question.

::: check chk:the-spring-of-the-air
1. A closed syringe holds 60 mL of air at 100 kPa. You press it slowly to 40 mL. What is the pressure inside?
2. The gauge of a car tyre shows 250 kPa. What is the pressure of the air in the tyre?
3. You halve the volume of a gas three times, one after the other. The temperature stays the same. How many times larger is the pressure at the end?
4. A friend says: "The air in the syringe gets smaller, because its molecules are squeezed." What do you answer?
:::
