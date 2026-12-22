---
title: Surfaces
---

A car starts in the street on a cold morning. For the first minutes the gas from its pipe is dirty. It has carbon monoxide in it, nitrogen monoxide, and petrol that did not burn. Then the air behind the car gets better, and nobody has changed anything. In tests, from 60 to 80 percent of all the unburnt petrol came out of the car in this short time at the start [@lee2025]. What has to get warm?

First a warning, because one of these gases kills. Carbon monoxide has no colour and no smell, so you cannot notice it, and it can kill you before you know that it is there [@epaco2026]. No engine may run in a closed room or in a garage, not even with the door open. This holds for a car with the device of this section too. As long as the device is cold, it does nothing against the gas.

In the pipe under the car sits a block of ceramic with a little metal on it: platinum, palladium or rhodium. It has no moving part and uses no power. It is a catalyst for three things at once. We follow one of them:

::: reaction rxn:cat-monoxide (Carbon monoxide burns on a metal)
$$ \ce{CO(g) + 1/2 O2(g) ->[\text{metal}] CO2(g)} $$
:::

Both gases are there, and the reaction gives out 283 kJ for each mole. Without the metal they pass each other and leave the pipe as they came.

## Much wall in a small box {#sec:cat-much-wall}

The reaction happens on the metal, so only its surface counts. An atom of platinum inside a lump does nothing. So the block has to put as much wall as possible in the way of the gas (@fig:cat-exhaust-pipe).

::: figure fig:cat-exhaust-pipe {fig=p2-07-exhaust-pipe width=1}
A converter in three steps, each nearer than the one before. (a) The block sits in a wide part of the pipe. (b) It has 600 channels on a square inch [@aoyama2024]. A thin layer of oxide covers their walls, drawn thicker here than it is. (c) Small grains of metal sit on the lumps of the oxide.
:::

::: estimate est:cat-wall (How much wall is in one litre?)
There are 600 channels on a square inch, which is $(\qty{25.4}{mm})^2$. So from one channel to the next it is $25.4/\sqrt{600} = 1.04$ mm. The walls are 0.11 mm thick, and each channel is 0.93 mm wide.

Take a cube of 1 litre, which is 100 mm long. Its front has $(100/1.04)^2$ or about 9200 channels. Each has four walls, 0.93 mm wide and 100 mm long, together 372 mm². All of them have $9200 \times 372$ mm², which is 3.4 m². That is a bed sheet in a box of milk (@fig:cat-box-and-sheet), and the gas still passes easily.
:::

::: figure fig:cat-box-and-sheet {fig=p2-07-box-and-sheet width=0.8}
One litre of the block, and the area of the walls inside it. Both have the same scale.
:::

And this is only the smooth wall. The oxide on it is rough and full of holes. The metal comes last, in grains so small that you need an electron microscope to see them. For a new converter layer, a paper of 2024 gives a width of 26 nm [@aoyama2024]. Even there, only one palladium atom in 22 lies at the surface. The other 21 hold it up. @fig:cat-at-the-surface shows why the grains should be small.

::: figure fig:cat-at-the-surface {fig=p2-07-at-the-surface width=1}
Cubes of metal atoms, cut through the middle. Dark atoms lie at the surface. The percentages count the whole cube, with the two faces that the cut does not show. For one atom in 22, such a cube has about 130 atoms along an edge.
:::

## Land, split, meet, leave {#sec:cat-land-split}

What does the metal do with the gas? @fig:cat-surface-steps shows it from the side. A CO molecule that hits the metal can stick to it, with its carbon atom down. We say that it is [adsorbed]{.idx}: held at the surface, not soaked up inside. An $\ce{O2}$ molecule sticks too, and then it does something that it hardly ever does in the gas. It comes apart into two atoms, and each of them sits on the metal.

::: figure fig:cat-surface-steps {fig=p2-07-surface-steps width=1}
A piece of metal from the side, with the same atoms above it in each picture. Carbon is dark, oxygen red. (a) Two molecules of CO and one of $\ce{O2}$ come down. (b) The oxygen has split. (c) Each CO meets an oxygen atom. (d) Two molecules of $\ce{CO2}$ leave, and the places are empty again.
:::

That is the trick. In the gas, the bond in $\ce{O2}$ costs 498 kJ/mol. On the metal two new bonds, one from each oxygen atom to the surface, form while the old one breaks. So the high hill is gone. What remains is a hill of about 100 kJ/mol, when a CO and an oxygen atom meet on the metal, and only about half of that when the surface is full [@ertl2007].

Compare it with the circle of @sec:a-cycle. The empty place is the catalyst: it is there at the start and at the end. The adsorbed molecules are the intermediates. How do we know all this? Gerhard Ertl and others watched single layers of such molecules on clean metal in a vacuum for decades. He told the story when he got the Nobel Prize in 2007 [@ertl2007].

## Two guests, one kind of place {#sec:cat-two-guests}

You know what comes when places are few. Ammonia falls apart into nitrogen and hydrogen on a hot tungsten wire. In a book of 1929 there is a run that began with 200 mm of mercury of ammonia. After 500 s 59 mm were gone, and after 1000 s 112 mm [@hinshelwood1929]. In the second half nearly as much went as in the first, though there was less ammonia left. The wire was full. It is the enzyme of @sec:enzymes once more, with order zero, and without any protein.

In the exhaust pipe two guests need the same places. What does that change?

::: model mod:cat-two-guests (Two guests)
A surface has many equal places. Each is empty, or holds one CO, or holds one O.

- A guest comes to the empty places at a rate that goes with its amount in the gas, and it leaves again.
- Both do this so fast that the reaction hardly disturbs it, as in the fast first step of Chapter 6.
- The guests lie on the places by chance.
:::

::: derivation der:cat-two-guests (Too many guests of one kind)
For CO as many land in a second as leave. The landing goes with its amount in the gas times the empty share of the places, and the leaving goes with the share that holds CO. So the share with CO is a multiple of the empty share. Call the multiple $b$: it is large when there is much CO, and when the metal holds it strongly. In the same way the share with O is $o$ times the empty share. The three shares together are 1, so
$$ \text{empty} = \frac{1}{1+b+o}, \qquad \text{with CO} = \frac{b}{1+b+o}, \qquad \text{with O} = \frac{o}{1+b+o}. $$
The reaction needs a CO beside an O. By chance this goes as the product of the two shares:
$$ r = k\,\frac{b\,o}{(1+b+o)^2}. $$ {#eq:cat-two-guests}
Take away the oxygen, and the share with CO is $b/(1+b)$. With $b = [\ce{S}]/K_\mathrm{M}$ this is the busy share of @eq:cat-saturation.
:::

::: lean der:cat-two-guests
**A computer checked this.** Lean took the three shares and the product of two of them, and checked @eq:cat-two-guests. It also found the best amount of CO: the rate is highest at $b = 1 + o$ and at no other place. That the guests lie by chance is an assumption. On a real metal, molecules of one kind may prefer to sit together.
:::

Now add more and more CO and keep the rest. At first $b$ is small, and the rate grows with it. But below the line stands a square. When $b$ is large, the rate goes as $b/b^2 = 1/b$. More CO makes the reaction of CO slower! With $o = 1$ the best is $b = 2$, and at $b = 20$ only a third of that rate is left (@fig:cat-crowding).

::: figure fig:cat-crowding {fig=p2-07-crowding width=1}
Rate against the amount of CO, from @eq:cat-two-guests with $o = 1$. Beside it 64 places from above, filled by chance as the law says: CO dark, oxygen red. At "few" and at "crowded" the rate is the same, for opposite reasons.
:::

The enzyme could only be full. This surface can be full of the wrong thing. For the real metal it is even worse, because an $\ce{O2}$ needs two empty places side by side to split, and we counted them one by one.

The model is also too fair. It treats the two guests alike, so in it too much oxygen blocks the metal as well. On real metals the CO molecules pack closely and shut the oxygen out, while the oxygen atoms lie in an open pattern with room for CO between them [@ertl2007]. So it is the CO that blocks. And an oxygen atom hardly ever leaves as it came. It waits for a CO and leaves as $\ce{CO2}$.

So this is what happens on the cold morning. The CO holds on to the metal and covers it. No oxygen gets in. The converter is not too slow. It is blocked. At about 180 °C and above, CO molecules begin to leave all the time and make room, and oxygen can land [@ertl2007]. @fig:cat-light-off shows what follows.

::: figure fig:cat-light-off {fig=p2-07-light-off width=0.8}
The share of the CO that burns in one channel, for two amounts of CO in the gas. It is computed from the crowded law with little oxygen on the metal. We chose the numbers, among them 80 kJ/mol to pull CO off the metal and 50 kJ/mol for the meeting. Trust the shape and the order of the two curves. Their places on the axis come from our choice, so do not compare them with the 180 °C of the text.
:::

Look at the shape. At the left end the curve already climbs fast, because warmth does two things there: it frees places, and it makes the meetings succeed. Then the curve turns up, and from half to the top it needs only five degrees or so. A rate that follows the law of Arrhenius does not do this. Once some CO has burnt, there is less of it to block the rest, so the rest burns faster. This is called the [light-off]{.idx} of the catalyst. And with less CO in the gas it comes earlier.

In a real pipe the heat of the reaction helps as well. When 1 percent of CO in the gas burns, one mole of gas gets 2.83 kJ. Hot nitrogen needs about 30 J to warm one mole by one kelvin. So the gas gets nearly 100 K hotter on its way through the block.

## Not too tight {#sec:cat-not-too-tight}

If a metal that holds CO too well blocks itself, should we take one that holds it badly? Then hardly any molecule stays long enough to react. Something in the middle must be best. This was the thought of Paul Sabatier a hundred years ago: a good catalyst holds its guest neither too weakly nor too strongly [@suvarna2025].

You can see it in measured numbers. In 1960 Rootsaert and Sachtler looked at the vapour of methanoic acid, $\ce{HCOOH}$ (formic acid on many labels), which falls apart on a metal into $\ce{CO2}$ and $\ce{H2}$. For each of twelve metals they found the temperature at which the reaction has the same rate (@fig:cat-volcano). The lower this temperature, the better the metal. As a measure of the hold they took the heat that is given out when the metal and the acid make a salt.

::: figure fig:cat-volcano {fig=p2-07-volcano width=0.8}
Methanoic acid on twelve metals. The best are at the top. The dashed lines go through the metals at the two sides. The numbers of 1960 were read from the old graph by others [@suvarna2025], to about 1 K.
:::

The graph has two slopes and a top, and it is called a [volcano plot]{.idx}. Gold holds the acid too weakly and needs 521 K. Tungsten holds it too strongly and needs 526 K. The two are bad for opposite reasons. At the top is platinum with 351 K, which is 78 °C.

Is this a law? Palladium and rhodium have the right hold and lie 40 to 60 K below the top. So the hold is not the whole story, and the authors of the old graph used the heat of a solid salt, not of a molecule on a surface. But the plot does what a good idea should do. It tells you where to look for the next catalyst, and that you should not look among gold and tungsten.

## Worn out {#sec:cat-worn-out}

A catalyst is there again at the end of each turn. Then why does a car need a new converter some day?

One reason is heat. The grains of metal move, meet and grow together. The team of 2024 kept some of their layers at 900 °C and at 1000 °C, as an old car would, and then let CO settle on them and measured how much stayed. A gram of palladium held 9.42 mL of CO when new, 2.65 mL after 900 °C and 1.29 mL after 1000 °C. So the surface had shrunk, and the grains had grown: from 26 to 93 and 191 nm, by the numbers of the paper [@aoyama2024]. No palladium was lost. It had only gone where no gas can reach it (@fig:cat-grains-grow).

::: figure fig:cat-grains-grow {fig=p2-07-grains-grow width=1}
The same mass of palladium in grains of the three widths of the paper. The surfaces go as 7.3 to 2.1 to 1, like the measured amounts of CO.
:::

::: example ex:cat-grains (From the CO to the width of the grains)
The amount of CO that settles measures the surface of the metal. From new to 1000 °C this surface fell by the factor
$$ \qty{9.42}{mL} / \qty{1.29}{mL} = \qty{7.30}{}. $$
Let $x$ be how many times wider the round grains have become. One wide grain holds as much metal as $x^3$ small ones, and it has the surface of $x^2$ small ones. So for the same mass the surface falls by $x^3/x^2 = x$. The grains are 7.30 times as wide as before, and in each of them is the metal of
$$ \qty{7.30}{}^3 = \qty{389}{} $$
small ones. The widths in the paper, 26.1 and 190.7 nm, have the same ratio. This is no second proof, for they were probably computed from the CO in this way.
:::

The other reason is a guest that never leaves. Until the 1970s petrol had a lead compound in it. Lead ruins a converter, and so petrol without lead came to the pumps in the United States in 1975, together with the first converters [@epacars2026]. Two years before, a study had confirmed that this lead was a danger to people as well. In 1996 it was banned from the petrol of cars.

Was it worth it? In the 1950s a typical new car in the United States gave out 87 g of carbon monoxide on each mile. New cars are now about 99 percent cleaner than those of 1970 [@epacars2026]. The converter did not do this without help: engines and fuels changed as well.

::: check chk:surfaces
1. In @fig:cat-surface-steps, which atoms of the metal are the catalyst, and which things are intermediates? Write the steps as equations, with a star, $*$, for an empty place, and add them up.
2. In @eq:cat-two-guests let $b = 1$. For which $o$ is the rate largest? Try $o$ = 0.5, 1, 2 and 4.
3. A friend has a plan to make a converter better, by melting its platinum into one shiny sheet, "so that nothing gets lost". What do you say?
4. Two metals reach the same rate at the same high temperature. How could you find out which of them holds the molecule too weakly and which too strongly?
:::
