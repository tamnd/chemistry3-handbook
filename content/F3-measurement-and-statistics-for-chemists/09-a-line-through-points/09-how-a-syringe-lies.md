---
title: How a syringe lies
---

**Not yet tested by a person.** We planned this lab on paper. No person has done the twenty fills yet, and each mass that we print here is simulated.

## The question

A syringe says 10 mL, and your scale says 9.6 g. Something is wrong by four percent. But where does the lie sit?

There are two places. The distance from mark to mark can be wrong. Then each millilitre is a little too small, and the error grows with the volume. Or something is lost at each fill, always the same amount: you read the wrong edge of the seal, or a drop stays at the tip. Then a small fill and a large one have the same error. One fill at 10 mL cannot tell these two apart. A line can, because it has two numbers (@fig:fit-lab-two-lies).

::: figure fig:fit-lab-two-lies {fig=f3-09-lab-two-lies width=1}
Three syringes on paper. Dashed: a true one. The marks of (b) stand too close together, and the lie grows. The fills of (c) all lack the same amount, and the line starts below zero. At 10 mL the two lies are equal. They are drawn much too large.
:::

Write down your guess before you start: the lie of my syringe sits mostly in ______, because ______.

::: lab lab:fit-syringe (How a syringe lies) {kind=home kit=kitchen,pharmacy,measuring materials="water, syringe 2 pieces, safety-glasses 1 piece"}

You weigh ten fills, one at each mark from 1 to 10 mL, and draw the line. Then you plan ten more. It takes less than an hour.

::: safety

Read this first. The lab uses only water, but water, a scale and a syringe can each cause trouble.

- **Wear:** safety glasses, each person at the table, whenever the syringe is in use. A syringe that is pushed hard squirts, and its tip points up in the first step.
- **The syringe:** use a new one from the pharmacy that never had a needle. Keep its small cap away from small children, because they can choke on it. After the lab write "lab" on the syringe, and never give medicine or food with it.
- **The scale:** use one that runs on a battery. Water and the socket stay apart, so a scale with a cable does not take part. Wipe up drops on the scale and on the floor at once, because a wet floor is slippery.
- **The battery:** small scales often have a button battery. One that sticks in the throat of a child does severe damage within two hours [@poisoncontrolbattery2026]. So the lid of the battery stays closed, and after the lab the scale goes where no small child can reach it.
- **Throw away:** the water goes into the sink. Nobody drinks it, because it has been through the lab syringe. Wash the cup with soap.
- **If something goes wrong:** when somebody chokes or has swallowed a part or a battery, call the emergency number of your country at once. Do not make the person vomit. Write it here before you start: ______

:::

**On the table.**

| Thing | What to look for |
| --- | --- |
| Syringe of 10 mL, without a needle, and a second one for the end | marks at each 0.2 or 0.5 mL, and some room above the last one |
| Scale | a step of 0.01 g or 0.1 g |
| Cup on the scale | light, and wide enough for the drops |
| Glass with water | it has stood in the room for an hour |
| Paper towel, pencil, a table with ten rows | one row for each fill, with its number, its mark and its mass |

Switch the scale on and wait five minutes. Then do one fill that does not count, so that the tip and the cup are wet from the start.

**One fill.** It has the three steps of @fig:sca-lab-syringe.

1. Draw water in past the mark. Turn the tip up, and tap the barrel until the air is at the tip, and push slowly until the air is out.
2. Hold the syringe over the glass and push slowly until the seal stands at the mark. Hold your eye at the height of the mark, and read the edge of the seal that touches the water.
3. Set the scale with the cup to zero. Turn the tip down into the cup, clear of the water, and empty the syringe in one steady push. Read the display and write down all its digits.

**Ten fills.** Take the marks in this order: 7, 2, 10, 5, 1, 8, 4, 9, 3, 6 mL. If you go from 1 to 10, everything that drifts looks like a slope (@sec:fit-ends-hide). In a mixed order it looks like scatter, and you can see scatter (@fig:fit-lab-mixed-order). Every fill counts, also one that you do not like. If you saw a bubble or a lost drop, write it into the row. @fig:fit-lab-three-fills shows three of the ten.

::: figure fig:fit-lab-mixed-order {fig=f3-09-lab-mixed-order width=1}
Ten fills of a true syringe on paper, with an error that grows by 0.02 g from one fill to the next. (a) From 1 to 10 mL the error climbs with the mark, and the slope comes out 0.02 g/mL too large. (b) In our order the line stays level.
:::

::: figure fig:fit-lab-three-fills {fig=f3-09-lab-three-fills width=1}
Three of ten simulated fills, at 2, 5 and 10 mL. The syringes are drawn before the push and the displays after it. The scale was set to zero before each fill.
:::

:::

## What you see, what the particles do, what the symbols say

**You see:** the masses grow by nearly the same step from mark to mark, about 1 g for 1 mL.

**The particles:** 1 mL of water has about $3.3\times10^{22}$ molecules, and between two marks the seal pushes out nearly this number each time. But the seal stops at the end of the barrel, and the tip stays full (@fig:fit-lab-dead-volume). These molecules were there before the fill and are there after it. They do not reach the cup, and the marks do not count them. So a full tip is no lie. A lie that is equal for all fills comes from an eye that reads the wrong edge, or from a drop that hangs on the outside and falls into the cup only sometimes.

::: figure fig:fit-lab-dead-volume {fig=f3-09-lab-dead-volume width=0.9}
Two things at the ends of the barrel. (a) The seal is at zero, and the tip is still full. This water never counts. (b) An eye that reads the far edge of the seal sees 5 mL when the water ends at 4.2 mL. It loses the same volume at each mark.
:::

**The symbols:** let $x$ be the mark and $y$ the mass. Then

$$ y = A + Bx. $$ {#eq:fit-syringe-line}

The slope $B$ is what one millilitre of the marks puts on the display. At 20 °C a true millilitre puts 0.997 g there. It has 0.998 g, and the air carries a thousandth of it, as @eq:tru-air says. At 25 °C it is 0.996 g, and at 30 °C 0.995 g. The constant $A$ is what each fill has too much or too little.

## The analysis

We foretell the uncertainties, because they need only the places of the points and a scatter. With 0.058 g for one fill, the slope will be good to 0.006 g/mL and the constant to 0.04 g. We do not foretell $A$ and $B$. These are what you want to find out.

1. **The points.** Draw the mass against the mark. Lay a ruler on them and guess the slope.
2. **The line.** The mean mark is 5.5 mL and $S_{xx} = 82.5$ mL². So $B$ is the sum of $(x - 5.5)\,y$ over your ten fills, divided by 82.5, and $A = \bar{y} - 5.5\,B$.
3. **What is left.** Compute the ten residuals. Draw them against the mark, and once more in the order of the work. Look for the shapes of @fig:fit-residuals-four-shapes.
4. **The doubt.** Compute $u$ with @eq:fit-scatter. Then $u_B = u/\sqrt{82.5}$ and $u_A = 0.68\,u$. For eight degrees of freedom $t_{95} = 2.31$.
5. **The verdict.** Does $B \pm 2.31\,u_B$ hold the number of a true millilitre? Does $A \pm 2.31\,u_A$ hold zero? Now you know where the lie sits.

@fig:fit-lab-line shows how it can look. The right side is worth the work: it takes away what you expect and draws only the lie.

::: figure fig:fit-lab-line {fig=f3-09-lab-line width=1}
A simulated result. Left: ten masses and their best line. The lie cannot be seen. Right: the same masses after we took 0.997 g away for each millilitre. The line starts below zero, so something is lost at each fill, and it goes down, so the marks lie too.
:::

| | Simulated | Yours |
| --- | --- | --- |
| Slope $B$, g/mL | 0.976 | |
| $u_B$, g/mL | 0.006 | |
| Constant $A$, g | $-0.13$ | |
| $u_A$, g | 0.04 | |
| Scatter $u$ of one fill, g | 0.057 | |

In the simulation both are found. The slope is 0.021 below 0.997, more than three of its uncertainties. So a millilitre of the marks holds 0.979 mL, or the scale shows two percent too little. The line cannot tell these two apart, because both sit in the slope. A coin whose mass you know can (@sec:what-repeating-cannot-do). The constant is three uncertainties below zero. Each fill lacks $0.13/0.976 = 0.13$ mL.

And now you can repair your syringe on paper. If you need $y$ grams, fill it to the mark $x = (y - A)/B$. This is @sec:reading-back once more.

**Ten more fills.** You want a better slope. Before you start, compute $u_B$ for the plan that you like best, with your own $u$. We take five fills at 1 mL and five at 10 mL, because the first ten have shown no bow. The formula promises $0.057/\sqrt{202.5} = 0.0040$ g/mL. The simulated ten gave $0.975 \pm 0.004$, and all twenty together $0.975 \pm 0.003$ (@fig:fit-lab-ten-more). Do your two slopes agree? Their difference scatters by $\sqrt{u_{B1}^2 + u_{B2}^2}$, here 0.007 g/mL.

::: figure fig:fit-lab-ten-more {fig=f3-09-lab-ten-more width=1}
Two plans for ten fills, simulated, drawn as the lie. (a) The first ten. (b) Ten more at the two ends. The scatter of one fill is about the same, but the slope of (b) is known to 0.004 g/mL and that of (a) to 0.006 g/mL.
:::

## It did not work?

These are the causes that we expect, because nobody has sent us a result yet.

- **One residual is far below the others.** A bubble can only take water away, never add some. @fig:fit-lab-bubble shows what it does. If you wrote "bubble" into the row, do this fill again, and report both.
- **The residuals climb or fall in the order of the work.** The scale drifts. Wait longer, and set it to zero right before each push.
- **The residuals form a bow.** The barrel may not be equally wide from end to end, so the same step of the marks holds more at one end than at the other. An eye that you keep at one height for all marks makes no bow. It looks down on some marks and up at others, but this error changes evenly from mark to mark, so it hides in the slope. Move your eye with the mark.
- **The masses at 1 and 2 mL jump.** The step of your scale is 0.1 g. The line helps you here, since it takes a mean over all ten. Give the constant one digit only.

::: figure fig:fit-lab-bubble {fig=f3-09-lab-bubble width=1}
Residuals of the simulated fills. (a) The ten fills of @fig:fit-lab-line. (b) The same ten, but a bubble of 0.3 mL sat in the syringe at 6 mL. The slope moves by only 0.002 g/mL, because this point stands near the middle. The scatter grows from 0.057 to 0.081 g.
:::

## Change one thing

The safety box holds for these too: glasses on, and a second syringe is also new, without a needle, with its cap away from small children, and gets the word "lab" afterwards.

- Read the other edge of the seal, on purpose, for five fills. Foretell which of the two numbers changes, and by how much.
- Touch the inside of the cup with the tip after each push. Does the constant move towards zero?
- Take water from the fridge. Which number changes, and could you see it with your $u_B$? Cold water has 1.000 g/mL at 5 °C.
- Take a second syringe of the same packet. Is its slope the same? Then the lie comes from the factory or from the scale, and not from your hand.
