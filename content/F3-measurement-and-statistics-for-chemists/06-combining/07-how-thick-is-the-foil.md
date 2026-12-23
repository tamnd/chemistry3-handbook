---
title: How thick is kitchen foil?
---

**Not yet tested by a person.** We planned this lab on paper. Nobody has done it yet, and the displays that we print here are simulated.

## The question

Kitchen foil is so thin that a ruler cannot see its thickness. But a scale can find it, with a ruler and one formula. A second road needs no scale: you fold the foil until it is thick enough for the ruler. Both roads give a number, and for each number you say how uncertain it is. Then you see if they agree.

Write down your guess before you start: the foil is ______ thousandths of a millimetre thick, and the better road is ______, because ______.

::: lab lab:prp-foil (How thick is kitchen foil?) {kind=home kit=kitchen,pharmacy,measuring adult=true materials="aluminium-foil 4 pieces, gloves 4 pieces, pocket-scale 1 piece, safety-glasses 2 pieces"}

You cut four sheets of aluminium foil, weigh them, and fold them. It takes about an hour. A child of six years or more can take part with an adult, and the adult does the cutting.

::: safety

Read this first. Nothing here is wet or hot. The trouble can come from the edges of the foil and from the battery of the scale.

- **Small children:** no child under six years is in the room, because a strip of foil or the battery of the scale can be swallowed.
- **Wear:** everybody at the table wears safety glasses, from the first cut until the foil is in the bin. A corner of a sheet can hurt an eye. Whoever holds foil wears gloves too, a pair for each person. The edge of a sheet can cut the skin like the edge of paper. Nobody runs a finger along it, and nobody presses a fold flat with a finger. The cover of a book does this.
- **Cutting:** only the adult cuts, with scissors, and nobody else has a hand on the sheet. The foil does not come off the roll over the teeth of the package.
- **Where the foil never goes:** into a microwave oven, near a socket or a cable, near a battery, into a liquid, into a mouth. It lets a current through.
- **The scale:** use one that runs on a battery and not on a cable. Do not put more on the scale than the largest load that is printed on it.
- **The battery:** small scales often have a button battery. One that sticks in the throat of a child does severe damage within two hours [@poisoncontrolbattery2026]. So the lid of the battery stays closed, and after the lab the scale goes where no small child can reach it.
- **Throw away:** all foil goes to the metal recycling or into the waste bin, with the small strips from the cutting. Look on the floor too, because a pet or a small child can swallow a strip. The gloves go into the waste bin. Wash your hands at the end.
- **If something goes wrong:** a cut goes under running water and gets a plaster, and if it does not stop bleeding, a doctor looks at it.
- **If something hurts an eye:** do not rub it, and see a doctor on the same day. If something has gone into the eye, do not pull it out, and call the emergency number at once [@nhseye2026].
- **If something is swallowed:** when somebody may have swallowed a battery, or cannot breathe, call the emergency number of your country at once. For a piece of foil call the poison centre. Do not make the person vomit. Write both numbers here before you start. Emergency: ______ Poison centre: ______

:::

**On the table.** A roll of foil, scissors, a ruler of 30 cm with millimetres, a pocket scale with a step of 0.01 g, a heavy book, two sheets of paper, a pencil. The table is dry and at least a metre from the next socket.

**Part one, by mass.**

1. The adult cuts four sheets, each about 30 cm by 30 cm. Straight edges matter more than round numbers.
2. Measure both sides of each sheet to the nearest millimetre, and write them down as $a$ and $b$.
3. Fold the first sheet loosely, so that it fits on the pan and touches nothing else. Look if the empty scale shows zero. Weigh the sheet and write down $m$.
4. Do the same with the other three. Weigh each sheet by itself.

**Part two, by folding.**

5. Open the first sheet again on the table. Fold it in the middle six times, each time across the longer side. Put it between two sheets of paper after each fold, and press the cover of the book on it. After six folds you have a small square of 64 layers (@fig:prp-lab-fold).
6. Do the same with the other three sheets.
7. Put the four squares on each other, 256 layers. Lay the book on the pile for one minute. Take the book away, stand the ruler beside the pile, and read the height in the middle of a side. Write it down to half a millimetre.

::: figure fig:prp-lab-fold {fig=f3-06-lab-fold width=0.95}
Six folds of one sheet. The square gets smaller, and the number of layers doubles each time. The sizes are to one scale, and the numbers are the layers.
:::

:::

## What you see, what the particles do, what the symbols say

**You see:** a sheet that floats when you let it fall, and that has a mass of less than 4 grams (@fig:prp-lab-three-views). The small square from the same sheet feels like a piece of metal.

**The particles:** in aluminium each atom has the room of a cube with an edge of 0.255 nm. So a foil of 15 thousandths of a millimetre is about 59,000 atoms thick. One such thousandth is a micrometre, 1 µm.

**The symbols:** the volume of a sheet is its area times its thickness $t$, and the mass is $\rho$ times the volume. So
$$ t = \frac{m}{\rho\,a\,b}. $$ {#eq:prp-foil}
The density of aluminium is 2.699 g/cm³ [@nistattenuation2026].

::: figure fig:prp-lab-three-views {fig=f3-06-lab-three-views width=1}
Three views of one sheet. You see an area and feel nearly no mass. The atoms lie in many thousands of layers, of which a few are drawn. The formula goes from the mass to the thickness. Particles not to scale.
:::

## The analysis

**The first road.** All steps are products and quotients, so we work in percent, by @eq:prp-relative. Here is the budget of one sheet of our simulated run, with $m = 3.70$ g and both sides 30.0 cm. By @eq:prp-foil it is 15.23 µm thick.

| Line | What we know | How do we know? | $u_i$, percent | New for each sheet? |
| ----------------------- | ----------- | ------------------ | ------ | ------ |
| factor of the scale | ±2 percent | our guess | 1.15 | no |
| density of the foil | ±0.5 percent | our guess, it is not pure aluminium | 0.29 | no |
| ends of both sides | ±1 mm each | the eye and the scissors, our guess | 0.27 | yes |
| the ruler itself | ±0.5 mm in 300 mm | our guess | 0.19 | no |
| steps of the display | 0.01 g, two times | read from the display | 0.11 | yes |
| **together, one sheet** | | | **1.24** | |

Look at the two lines about length. Your eye is new at each end, so the two sides are separate there: $\sqrt{2} \times 0.19 = 0.27$ percent. But the ruler is the same for both sides. If it is too long, it is too long two times, and we count $2 \times 0.096 = 0.19$ percent. One tool, one line (@sec:prp-one-cell). @fig:prp-lab-ends-and-ruler shows the two cases, and @fig:prp-lab-budget has all the lines.

::: figure fig:prp-lab-ends-and-ruler {fig=f3-06-lab-ends-and-ruler width=1}
The two lines about length, for one sheet. (a) The eye sets the ends of each side anew, and the same ruler lies along both sides. (b) The two errors of the ends know nothing of each other, so they add like the sides of a right angle. (c) The error of the ruler comes two times with the same sign, so the two lengths add in a line. Both sums are in percent and to one scale.
:::

::: figure fig:prp-lab-budget {fig=f3-06-lab-budget width=0.85}
The lines of the budget for one sheet, in percent of the thickness, and their total. Without the scale only 0.45 percent would be left.
:::

1. **Four sheets.** Compute $t$ for each sheet, then the mean and the standard deviation $s$. The lines with "yes" foretell a scatter of $\sqrt{0.27^2 + 0.11^2} = 0.29$ percent. Is yours larger? Then the sheets differ from each other, or your sides are less straight than you thought.
2. **The mean.** Which lines get smaller by $\sqrt{4}$, and which stay? Take $s/\sqrt{4}$ for all that changes from sheet to sheet. Then add the squares of the three lines with "no".
3. **The second road.** Divide the height of the pile by 256. The reading is good to ±0.5 mm. Turn this into percent.
4. **Together.** Draw both results with their bars, as in @fig:prp-lab-two-roads. Do they agree?

| | Simulated | Yours |
| ------------------------------------ | --------------------- | ------- |
| Masses of the four sheets, g | 3.70, 3.61, 3.63, 3.70 | |
| Sides $a$ and $b$, cm | 30.0 and 30.0, 29.9 and 30.0, 30.0 and 30.1, 30.0 and 30.1 | |
| Thickness, µm | 15.23, 14.91, 14.89, 15.18 | |
| Mean, µm | 15.05 | |
| $s$, µm (foretold: 0.04) | 0.18 | |
| By mass, µm | 15.05 ± 0.20 | |
| Height of 256 layers, mm | 4.5 | |
| By folding, µm | 17.6 ± 1.1 | |

::: figure fig:prp-lab-two-roads {fig=f3-06-lab-two-roads width=0.9}
The simulated run: the thickness from the mass of four sheets, and from the height of 256 layers. The program was given foil of 15.0 µm.
:::

**What we read from it.** The road with the scale is five times better. That is a surprise for many, because this road never looks at the thickness. And the two results do not agree well. They are 2.5 µm apart, more than two times the uncertainty of the gap.

The four sheets scatter by 1.2 percent, and the budget had foretold 0.3. So the foil itself is not the same everywhere. In our run we know that this is true, because the program made it so.

Why is the pile too high? No reading in the world will press the air out between the layers (@fig:prp-lab-air-between). Air makes the pile higher and never lower. So this cause has no place in a ±. It pushes to one side, and the honest sentence is: *"The foil is at most 17.6 ± 1.1 µm thick."*

::: figure fig:prp-lab-air-between {fig=f3-06-lab-air-between width=0.9}
Eight layers in a pile. (a) What the formula thinks. (b) What lies on the table: folds that do not close, and air. Heights enlarged.
:::

## It did not work?

These are the causes that we expect, because nobody has sent us a result yet.

- **The scale shows 0.00 g, or it jumps.** Some scales take a slow, small load for a walk of their own zero. Lay the pencil on the pan first, press the button for zero, and then lay the foil on it.
- **The thickness is off by ten or by a hundred.** The mass is in grams, the density in g/cm³ and the sides in centimetres. Then $t$ comes out in centimetres, and 1 cm is 10,000 µm.
- **The pile is higher than 7 mm.** The folds spring up. Press each fold with the book again, and read the height while the book lies on the pile. Then the thickness of the cover does not count, because you read to its lower side.
- **The sixth fold does not go.** Stop at five folds, 32 layers in each square and 128 in the pile. What does this do to the percent of the second road?

## Change one thing

The safety rules of the lab hold here too.

- Weigh all four sheets together. Which line of the budget gets smaller? Is it worth it?
- Compare your thickness with the number on the package, if there is one. First decide how far away it may be, and write this down.
- How much better would the first road be with a scale that is right to 0.1 percent? Compute it before you ask somebody for such a scale.
