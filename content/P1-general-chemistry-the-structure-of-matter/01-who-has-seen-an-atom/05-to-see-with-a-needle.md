---
title: To see with a needle
---

"Show me one," says the friend. Why not use a better microscope?

The trouble is the light. Light is a wave, and the crests of violet light are some 400 nm apart. Between two crests there is space for about 1600 atoms of copper in a row, as @fig:ato-wave-too-coarse shows. A wave does not notice a thing that is so much smaller than itself. Long waves of the sea roll past a thin post as if it were not there, and nobody can tell from the waves behind it how thick the post was. A better lens does not help. The light itself is too coarse.

::: figure fig:ato-wave-too-coarse {fig=p1-01-wave-too-coarse width=1}
Why light cannot show an atom. The wave is drawn to scale over a row of copper atoms, and the row is a line. Below, a small piece of the row is enlarged. The wave has the same height over all the atoms in it, so it carries no sign of them.
:::

There is another way to get to know a thing. Close your eyes and put a finger on a coin. You feel the edge, then the letters. You have an idea of the coin after a minute, and no light was needed. People who read braille do this all day. How would you do it with atoms? You need a small finger.

## A finger with one atom at its end

Take a needle of metal and make its tip so sharp that a single atom stands out at the end. In a laboratory this can be done [@nobel1986]. Bring it so close to a surface that the gap is only a few atoms wide, without touching. @fig:ato-needle shows the place.

::: figure fig:ato-needle {fig=p1-01-needle-over-atoms width=1}
The tip of the needle over the atoms of a surface. The three arrows show how much current goes to each atom of the tip. The dashed line is the way of the tip when the current is held steady.
:::

A small voltage lies between the needle and the surface. By the rules that you know, no current can flow, because there is a gap in the circuit. But a small one flows. Electrons are not little balls, and one of them can sometimes turn up on the other side of a thin gap. This is called [tunnelling]{.idx}. Chapter 6 of this volume tells more about the strange ways of electrons. Here you need only one fact, and it was measured: the current becomes about ten times smaller for each 0.1 nm that the gap grows [@binnig1986].

Ten times, for a tenth of a nanometre. Think of what this does for the needle. Its last atom is nearest. Atoms that sit 0.2 nm further back have a gap that is larger by two such steps. Each of them carries only
$$ \frac{1}{10} \times \frac{1}{10} = \frac{1}{100} $$
of what the last one carries. So the needle may be blunt and ragged, and the current still goes through one atom. This is the finger that we need.

Now the needle moves along the surface in lines, like a person who mows a lawn. Whenever it comes over an atom, the gap gets narrower and the current jumps up. A control lifts the needle until the current is as before. Between two atoms it sinks a little. The machine writes down the height at each place, and a computer paints high places bright and low places dark. This is a [scanning tunnelling microscope]{.idx}, or STM. Gerd Binnig and Heinrich Rohrer built it in Zürich. They worked at night and hardly dared to breathe, because each shake moves the needle. In the night of 16 March 1981 their curve showed for the first time, without doubt, how steeply the current falls [@binnig1986]. Five years later they received half of a Nobel Prize [@nobel1986].

## The picture

@fig:ato-graphite is such a picture. The sample was graphite, which also makes the lead of a pencil grey. Graphite is made of flat layers of carbon atoms. The picture was made in air at room temperature. No vacuum was needed.

::: figure fig:ato-graphite {fig=p1-01-graphite-stm width=1}
Left, the surface of graphite in a scanning tunnelling microscope. The picture was made by Frank Trixler, LMU München / CeNS, in 2007, and it is in the public domain [@trixler2007]. The bar of 0.5 nm belongs to the picture. Right, a drawing of the atoms on the same scale. The upper layer is black and the layer below it is grey. Only the atoms with an orange disc are bright on the left: they have no atom straight below them [@binnig1986]. The bright spots are therefore 0.246 nm apart, and not 0.142 nm, the distance between two neighbours.
:::

There they are. Each bright spot is the place of one atom of carbon. They stand in rows, all alike, and one could count them. Before you believe it, do what the friend would do: measure.

::: example ex:ato-graphite (Measure an atom's place)
We laid a ruler on the file of the picture. The bar of 0.5 nm is 92 picture points long. @fig:ato-brightness shows the brightness along a line that goes through seven spots in a row. The first is at 30 points and the seventh at 305 points. How far apart are the spots?

Seven spots have six steps between them, so one step is $(305 - 30)/6 = 45.8$ points. In nanometres:
$$ \qty{45.8}{} \times \frac{\qty{0.5}{}\ \text{nm}}{92} = \qty{0.249}{}\ \text{nm}. $$

X-rays give 0.2464 nm for the same distance in graphite [@handbookgraphite]. The difference is 1 percent.
:::

::: figure fig:ato-brightness {fig=p1-01-brightness-line width=1}
The brightness of @fig:ato-graphite along a line that climbs through seven spots, read by us from the picture. Black is 0 and white is 255. The tops are evenly spaced.
:::

You can do the same on the paper with a ruler. Take a long row and divide by the number of steps, because that makes your error smaller.

## Every second atom

Is it a trick, that only every second atom shows? It sounds like an excuse. We can test it with the balance, by the method of the last section.

The densest pieces of graphite have 2.23 g/cm³, and the layers are 0.336 nm apart [@handbookgraphite]. One atom of carbon has the room $12.011/(2.23 \times 6.022\times10^{23}) = 8.94\times10^{-24}$ cm³, or 0.00894 nm³. The room is as high as one layer. So on the surface each atom has an area of
$$ \frac{\qty{0.00894}{}\ \text{nm}^3}{\qty{0.336}{}\ \text{nm}} = \qty{0.0266}{}\ \text{nm}^2. $$

Now the picture, with our own 0.249 nm. In a row there is a spot every 0.249 nm. Three neighbours make a triangle with equal sides, so the rows are $0.249 \times \frac{\sqrt3}{2} = 0.216$ nm apart. Each spot has the area $0.249 \times 0.216 = 0.0538$ nm². That is 2.02 times as much. There are two atoms for each bright spot, and one of them stays dark. @fig:ato-two-atoms-for-each-spot has the count as a drawing.

::: figure fig:ato-two-atoms-for-each-spot {fig=p1-01-two-atoms-for-each-spot width=1}
The slanted box is the share of one bright spot, and boxes like it cover the whole surface. On the net of graphite the same box holds one atom that shows (black) and one that stays dark (white). Both are atoms of carbon.
:::

Look at what happened here. A balance and the number of molecules in a mole told us something about a picture that was made with a needle. They could have disagreed. They agree within a few percent.

## What the picture shows

A picture is an experiment too, and you may ask of it what it shows and what it does not.

*It shows* that the surface is not the same everywhere. It has a pattern at this size, regular over the whole picture. It shows how far apart the spots are. In this it says the same as the density and Perrin's grains.

*It does not show* the colour of an atom. The grey is paint, chosen by a person at a computer. Another person could paint the same heights in gold or blue.

*It does not show* an edge or a skin. The needle feels where electrons cross easily. The picture is a map of that, and not a photograph of balls. The dark atoms of graphite are as real as the bright ones.

*It does not show* what is inside. For that you need a different experiment, and Chapter 4 has it.

Since then people have learnt more with this finger. A report of 1990 has the title "Positioning single atoms with a scanning tunnelling microscope" [@eigler1990]. The needle can push an atom from one place to another. A thing that can be pushed is hard to call a mere way of speaking.

## Two hundred years

@fig:ato-time-line puts the steps of the chapter on one line.

::: figure fig:ato-time-line {fig=p1-01-evidence-time-line width=1}
The evidence of this chapter in the order of time. Above the line, what people found. Below it, what it told them. The distances on the line are not to scale.
:::

None of the steps is enough without the others. Dalton's portions could have been a rule without grains. Brown's motion could have had a cause that nobody had thought of. The picture could be a pattern of the machine. But the same size and the same number come out of all of them. When so many ropes lead to one place, you may say that something is there.

So what do you answer your friend? Not "it is in the book". You can say: "I can tell you how heavy one is, how large it is and how many are in this spoon. I can tell you four ways to find it out: with grains that thin out, with grains that wander, with a drop of oil on a pond, and with a needle. If you do not believe it, choose one of the four and find the mistake."

::: check chk:to-see-with-a-needle
1. The gap between the tip and the surface grows by 0.2 nm. What happens to the current?
2. Why can a needle feel an atom when light cannot show it?
3. In @fig:ato-graphite somebody measures 0.25 nm between two bright spots and says: "So the bond between two carbon atoms is 0.25 nm long." What is wrong?
4. Atoms of gold in a picture from an STM are often yellow. Where does the yellow come from?
5. Name one thing about atoms that the picture shows and Perrin's grains do not, and one that the grains show and the picture does not.
:::
