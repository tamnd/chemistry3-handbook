---
title: Pair by pair
---

**Not yet tested by a person.** We planned this lab on paper and with a program. No person has done it yet, and every reading that we print here is simulated.

## The question

You build a pile of your own, one pair at a time, and you read two numbers at each height. The first is the voltage at rest. The second is the voltage when the pile has to work, with a resistor of 100 ohm between its ends.

Most people expect that both numbers grow in the same way. Write down what you expect from four pairs, compared with one. At rest: ______ times as many volts. Through the resistor: ______ times as much current. My reason: ______.

There is a third number that you should guess before you read it. Between two pairs, a zinc strip lies directly on a copper strip. Volta took this place for the source. What will a meter say if you touch both of them there? ______

::: lab lab:sit-stack-by-stack (Pair by pair) {kind=home kit=kitchen,measuring,electric,pharmacy adult=true materials="water, salt 1.5 g, copper-strip 4 pieces, zinc-strip 4 pieces, resistor 1 piece, coffee-filter 2 pieces, measuring-jug 1 piece, gloves 4 pieces, safety-glasses 2 pieces"}

You lay zinc, wet paper and copper on top of each other, up to four pairs. The whole lab takes about an hour. Read the safety box to its end before you touch the strips.

::: safety {ghs=none}

An adult stays at the table from the first step to the last. Table salt needs no pictogram.

- **Wear:** everybody at the table, the adult too, wears safety glasses the whole time, and gloves for work with the strips. The edges of the strips are sharp. The adult cuts them and puts tape over the edges at the end that you hold.
- **Four pairs and no more.** The pile stays below 4 V. More pairs would teach nothing new here.
- **The strips are the only source of current.** No battery, no charger and no socket is ever joined to the pile. With a battery, salt water makes chlorine, which hurts the lungs.
- **No body is a part of the loop.** Volta and his guests felt the pile with wet hands and with the tongue. We read a meter. No strip touches a tongue or a wound.
- **Only salt water.** No vinegar, no other acid and no cleaning product comes on the paper.
- **An open window and no flame.** Wet zinc can make a trace of hydrogen, and hydrogen burns. Nobody wraps the pile up or puts it into a closed box.
- **The meter stays on volts of direct current.** Never turn it to amperes or to ohms in this lab. The lid of its battery stays closed.
- **Not for food.** Nobody tastes the salt water after the metals were in it. The spoon and the plate do not go back to the kitchen.
- **No child under six and no animal in the room.** The resistor and the clips are small enough to swallow. If somebody swallows one, call a doctor at once, and do not make the person vomit. Count them before the lab and after it.
- **A spill:** wipe it up with a wet cloth.
- **A cut:** rinse it with clean water and cover it.
- **In an eye:** rinse at once with running water, for at least 15 to 20 minutes, and take out contact lenses. Somebody else calls the poison centre during this time [@poisoncontrol2026].
- **Swallowed:** rinse the mouth and call the poison centre at once.
- **Throw away:** the salt water goes into the sink with much water on the same day. The sink is free of bleach and other cleaners. Never pour it onto a plant or into a pond. The paper goes into the waste bin. Rinse and dry the strips and keep them for the next lab. Wash your hands.
- **If something goes wrong, call the poison centre or the emergency number of your country.** Write the number here before you start: ______

:::

**On the table.** @fig:sit-lab-stack-by-stack shows the pile from the side.

- Four zinc strips and four copper strips, about 1 cm wide and 8 cm long.
- Two coffee filters, scissors and a ruler.
- A resistor of 100 ohm, a multimeter with its two wires, and two wires with clips.
- One wooden peg and a dry plastic plate that you will not need for food again.
- Water, 50 mL, and 1.5 g of table salt. That is a quarter of a teaspoon.
- A measuring jug, a plastic spoon and a dry cloth.
- Safety glasses and gloves for each person, and a wet sponge with a rough side.

::: figure fig:sit-lab-stack-by-stack {fig=p7-02-lab-stack-by-stack width=1}
The pile with two pairs, from the side and too thick. The zinc ends stick out to the left and the copper ends to the right. The meter stays at the lowest zinc and the highest copper. The resistor is joined only for the second reading.
:::

**Get ready.**

1. Put on the glasses and the gloves. Open the window. Rub the strips with the wet rough side of the sponge, rinse them and dry them.
2. Cut four pieces of coffee filter, 3 cm wide and 4 cm long. Fold each one, so that it is 1.5 cm wide and 4 cm long.
3. Stir the salt into the water. Set the meter to volts of direct current, in the range of 20 V.

**The first pair.**

4. Lay a zinc strip on the dry plate. Dip one folded paper into the salt water, let it drip off, and press it between two dry layers of cloth for a second. It should be wet and not drip.
5. Lay the paper on the zinc and a copper strip on the paper. The zinc sticks out to the left, and the copper to the right. The two metals must not touch. Hold the pile with the peg.
6. Touch the zinc end with the black wire of the meter, and the copper end with the red one. Wait until the number is steady. Write it down as $U_0$.
7. Clip the resistor between the two ends and turn the meter to the range of 2 V. Wait one minute. Read the voltage with the resistor in place, and write it down as $U_R$. Take the resistor off again, and turn the meter back to 20 V.

**The next pairs.**

8. Take the peg off. Lay a zinc strip directly on the copper, metal on metal, with its end to the left. Then add wet paper and copper. Put the peg back. The paper of one pair must not touch the paper of the next.
9. Do steps 6 and 7 with the black wire at the *lowest* zinc and the red one at the *highest* copper.
10. Only once, with two pairs: touch the lower copper and the zinc that lies on it with the two wires. Write down the number.
11. Go on to four pairs. Then take the pile apart. Do not leave it until the next day.

| Pairs | $U_0$, V | $U_R$, V | $I = U_R/(\qty{100}{ohm})$, mA |
| --- | --- | --- | --- |
| 1 | | | |
| 2 | | | |
| 3 | | | |
| 4 | | | |

:::

## What you see, what the particles do, what the symbols say

**You see:** wet paper between two metals, and a number. With the resistor the number falls at once, and it creeps down for a while.

**The particles:** zinc ions go into the wet paper and leave electrons behind. The electrons take the outer way. At the copper, oxygen from the air and $\ce{H+}$ from the water take them. In the paper sodium ions walk up and chloride ions walk down. At the dry border of copper and zinc electrons cross, and nothing is used up.

**The symbols:** each pair adds the same set of steps to the staircase, so $U_0$ grows by $E_1$ with each pair. Under load each pair also takes something away. The simplest guess is that it takes $rI$, with one $r$ for each pair. For $N$ pairs and a resistor $R$ this gives
$$ I = \frac{N E_1}{N r + R}. $$ {#eq:sit-pile}

::: example ex:sit-pile-adds (Four pairs and one resistor)
Say that a pair has $E_1 = \qty{0.90}{V}$ and $r = \qty{600}{ohm}$. The numbers are invented. How much current goes through 100 ohm with one pair and with four?

*At rest.* One pair gives 0.90 V and four give 3.6 V.

*With the resistor.* One pair: $0.90/(600 + 100) = \qty{1.29}{mA}$. Four pairs: $3.6/(2400 + 100) = \qty{1.44}{mA}$. Four times the zinc and the work, and 12 percent more current.

*Second way.* No number of pairs can give more than $E_1/r = 0.90/600 = \qty{1.50}{mA}$, because then each pair uses up all its volts inside itself. One pair is already at 86 percent of this, and four pairs are at 96.
:::

::: figure fig:sit-lab-load-line {fig=p7-02-lab-load-line width=1}
The current against the number of pairs, for two resistors. Computed with @eq:sit-pile for 0.90 V and 600 ohm in each pair. With 100 ohm outside, the pile fights with itself. With 10,000 ohm outside, each new pair helps.
:::

So more pairs help a thing with a *large* resistance, and they do next to nothing for a thing with a small one. For that you need larger strips, or a faster reaction.

## The analysis

1. *At rest.* Divide each $U_0$ by the number of pairs. The four results should agree within about a tenth. If they do, each pair brings its own steps along, and it does not matter what lies below it.
2. *Metal on metal.* Look at the number of step 10. It should be zero. There is a step of the potential at this place, and @sec:sit-voltmeter told you why the meter is silent about it.
3. *One pair under load.* Compute $r = R\,(U_0 - U_R)/U_R$ from the first row.
4. *Predict.* Put this $r$ and the first $U_0$ into @eq:sit-pile for two, three and four pairs. Write the three currents down. Then compare them with the table.

What do we expect? For one pair, something between 0.5 and 0.9 V at rest. This is a guess with reasons and not a sum. The copper does not stand in a solution of copper ions, so the 1.10 V of @fig:sit-staircase-of-a-cell do not apply. Oxygen and $\ce{H+}$ take the electrons, and neither is at rest with its partner here. The table of potentials has no line for that.

And why is $r$ so large? It is not the water. The paper is half a millimetre thick and has an area of 4 cm². With salt water of 0.5 mol/L in it, that is about one ohm. Hundreds of ohms must come from somewhere else, and only the borders are left. At the copper the reaction is slow, and it needs volts to go faster. So $r$ is a name for something that is no resistor at all. Chapters 7 and 9 open it up.

You have reached the goal with three things. They are a voltage that grows by equal steps, a current that hardly grows, and the zero between copper and zinc.

## No strips? Readings for you

A program made these numbers. They are simulated, and no person has read them on a real meter. Each pair has its own $E_1$ and its own $r$, a little different from the others.

| Pairs | $U_0$, V | $U_R$, V |
| --- | --- | --- |
| 1 | 0.72 | 0.103 |
| 2 | 1.44 | 0.116 |
| 3 | 2.15 | 0.118 |
| 4 | 2.89 | 0.120 |

The first row gives $r = 100 \times (0.72 - 0.103)/0.103 = \qty{599}{ohm}$. For four pairs @eq:sit-pile then says $4 \times 0.72/(2396 + 100) = \qty{1.15}{mA}$, and the table has 1.20. The program gave the second pair a smaller $r$ than the first. You cannot see that from the first row, and a real pile will surprise you more.

## It did not work?

These are the causes that we expect, because no reader has sent a result yet.

- **$U_0$ does not grow with a new pair.** Two wet papers touch at the edge, or a drop runs down the side. Then the liquid joins two pairs, and one of them works for nothing. Dry the edges and use less water.
- **$U_0$ gets smaller with a new pair.** This pair is upside down. That is worth a look, see below.
- **One pair shows almost zero.** Zinc and copper touch at a corner, past the paper.
- **$U_R$ falls all the time.** The oxygen in the paper is used up faster than the air brings more. Always read after one minute, and the rows stay comparable.
- **The metal border does not show zero.** One of the wires touches wet paper, or there is a grey skin on the zinc.

## Change one thing

- Turn one of four pairs upside down. Predict $U_0$ before you read it. @exr:sit-one-pair-wrong has the sum.
- Press the pile harder with a second peg. Does $U_0$ change? Does $U_R$? Which of the two feels the thickness of the paper?
- Lay a dry paper between two pairs, where zinc touches copper. What is the reading now, and which kind of particle is missing its way?
