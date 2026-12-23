---
title: A ball of clay
---

**Not yet tested by a person.** We planned this lab on paper. Nobody has done it yet, and the numbers that we print here are simulated.

## The question

The people with the silicon had a second road, the balance, and it told them something that no second ball could tell. You can do the same on a table. Make a ball, and find its volume in two ways that share as little as possible: once from its width, and once with water. Do the two agree within the limits that you gave them?

Write this down before you start. My two volumes will be apart by about ______ of their joint uncertainties. The road that I trust more is ______, because ______.

::: lab lab:con-clay-ball (A ball of clay, measured twice) {kind=home kit=kitchen,models,pharmacy,measuring materials="clay 30 g, water, syringe 1 piece, safety-glasses 2 pieces"}

One person needs about 40 minutes. A second person can watch, and wears safety glasses too. Somebody under twelve works together with an adult.

::: safety

Read this first. The lab uses only clay and cold water, but a few things still need care.

- **Wear:** safety glasses, everybody at the table, because a syringe that is pushed hard squirts, and in part two your eye is near the cup. Turn up long sleeves.
- **The water:** only cold water from the tap, in a plastic cup. Wipe up drops on the floor at once, because a wet floor is slippery.
- **The clay:** it is not food, and a small child can choke on a ball of this size. No small child is in the room, and none under six years. Keep the ball away from animals too.
- **The syringe:** use a new one from the pharmacy that never had a needle. Keep its small cap away from small children, because they can choke on it. After the lab write "lab" on the syringe, and never give medicine or food with it.
- **Throw away:** the water goes into the sink. Nobody drinks it, because it has been through the lab syringe. Wash the cup and the spoon with soap, and then your hands. The clay goes back into its box.
- **If something goes wrong:** when somebody chokes, do not wait, and call the emergency number of your country at once. If something hits an eye, let a doctor look at it. Write the number here before you start: ______

:::

**On the table.** A piece of modelling clay about as large as a walnut, of the kind that does not dry and does not go soft in water. (It has about 30 g, but you do not have to weigh it.) 1 plastic syringe of 10 mL, without a needle. One pair of safety glasses for each person at the table. A ruler with millimetres and two thick books of the same kind. A straight clear plastic cup that is a little wider than the ball. A spoon, tape, a cloth, paper and a pencil.

**Part one, the width.**

1. Roll the clay between your hands until it is as round as you can make it, about 30 mm wide. Work slowly at the end, and turn it often.
2. Stand the two books upright on the table, with the ball between them. Push them together until both touch the ball. They must not press it flat (@fig:con-lab-clay-balls).
3. Read the distance between the books on the ruler, to half a millimetre. Write it down.
4. Turn the ball to a new direction. Measure again, until you have ten widths.
5. Compute the mean $D$ and its standard uncertainty, and from them $V = \pi D^3/6$ with *its* uncertainty. Write the result on the paper *now*, before you touch the water. From here on you may not change it.

**Part two, the water.**

6. Put a strip of tape round the cup, a little higher than the ball will need. Its upper edge is your mark. Fill the cup with water up to the mark.
7. Lower the ball into the water with the spoon, and take the spoon out. The water now stands above the mark. Look for bubbles on the ball, and push them off.
8. Draw water out with the syringe until the level is at the mark again. You may need the syringe twice. Write down how many millilitres you took out.
9. Take the ball out, dry it with the cloth, and do steps 6 to 8 twice more.

:::

::: figure fig:con-lab-clay-balls {fig=f3-13-lab-clay-balls width=1}
Two roads to one volume. (a) The ball between two books that stand upright. (b) The ball in the water. The syringe takes out what stands above the mark.
:::

## What you see, what the particles do, what the symbols say

**You see:** a ball that looks round, and ten widths that are not the same. The water rises by the volume of the ball.

**The particles:** water and clay cannot be in the same place. So the ball pushes away as much water as it has room itself, with every dent and every hill. The water does not need a formula for a ball. This is the great difference between the two roads. The width only knows ten directions, and the formula fills in the rest.

**The symbols:** $V = \frac{\pi}{6}D^3$ has the width three times, and so an error of 1 percent in $D$ gives 3 percent in $V$. @fig:con-lab-three-times shows where the three come from.

::: figure fig:con-lab-three-times {fig=f3-13-lab-three-times width=1}
Why one percent becomes three. A cube of 100 parts whose edges grow by one percent gets three thin plates of one part each. What is still missing at the edges is far smaller. A ball does the same.
:::

## The analysis

1. **The width.** For a ball of 30 mm we expect about 14 cm³. If your mean width is known to 0.1 mm, this is a third of a percent, and the volume is known to 1 percent.
2. **The water.** Take the mean of your three values. Their scatter divided by $\sqrt{3}$ is the uncertainty.
3. **The comparison.** Divide the difference of the two volumes by the joint uncertainty, $\sqrt{u_1^2+u_2^2}$. Are you above 2?
4. **The search.** Whatever came out, write down what each road could have wrong in *all* its values. Do it also when the two agree.

| | Simulated | Yours |
| ------------------------------- | --------------------------------- | ----- |
| Ten widths, mm | 31.0, 30.5, 31.0, 31.0, 30.5, 30.5, 31.0, 31.5, 30.5, 30.5 | |
| Mean width, mm | 30.80(11) | |
| Volume from the width, cm³ | 15.3, uncertain by 0.16 | |
| Water, three times, mL | 14.4, 15.4, 14.6 | |
| Volume from the water, cm³ | 14.8, uncertain by 0.31 | |
| Difference, joint uncertainties | 1.4 | |

In our run the two roads are 1.4 joint uncertainties apart. Nobody would be worried. The width gives the shorter bar, and so most people would trust it more.

Now we open the program. It had a ball of 14.7 cm³ (@fig:con-lab-two-roads). The road with the *shorter* bar is the one that is wrong, by three and a half of its bars! The reason was built in on purpose. The books in the program leaned outwards a little, and each width came out 0.3 mm too large (@fig:con-lab-leaning-books). Ten widths, or a hundred, do not show this, for all of them have it. It makes the volume 3 percent too large, and the bar has only 1 percent.

::: figure fig:con-lab-two-roads {fig=f3-13-lab-two-roads width=0.95}
The simulated run. Each bar is one standard uncertainty to each side. The line is the ball that the program used.
:::

::: figure fig:con-lab-leaning-books {fig=f3-13-lab-leaning-books width=1}
Left: the books stand upright, and the distance between them is the width $D$ of the ball. Right: they lean outwards, and above the ball the distance is too large. The lean is drawn larger than it was.
:::

You have seen this before. The ten directions are the many balls of @sec:con-a-second-ball, and the lean of the books is the doubt that they share. Only the water could give a hint, because no book stands in it. Its bar was longer, and its value was better.

The laboratories work in the same way, with light in the place of the books and about a hundred thousand directions in the place of your ten. And they too ask what all these directions have in common.

## It did not work?

These are the causes that we expect, because nobody has sent us a result yet.

- **The ten widths differ by more than 3 mm.** The ball is an egg. Roll it again, with less pressure.
- **The widths get smaller from the first to the last.** You press the ball flat a little each time. Let the books only touch it.
- **The water differs by more than 1 mL from time to time.** The cup is too wide, so a small change in the level is a large volume. Take a narrower one. Look at the mark with your eye at the height of the water.
- **The water gives less than the width, each time.** The spoon takes some water out with it, or some stays in the syringe. Or your books lean.
- **The clay becomes slippery or colours the water.** Then it is a kind that takes up water. Use part one only, and look for another clay.

## Change one thing

The safety rules of the lab hold here too, for each person who takes part.

- Turn the books round, so that other covers touch the ball. If your mean moves by more than its uncertainty, you have found a shared doubt.
- Make a second ball from the rest of the clay, and measure both. What do the two balls share?
- Let another person at the table measure the same ball, without telling your result. Is the difference between two people larger than your bar? And why must you not tell?
