---
title: The liquid that stiffens
---

Near 115 °C sulfur melts. The yellow liquid runs well, a bit like a thin oil, and as it gets warmer it runs still better. So far it is a liquid like all others. Then, at 159 °C, something goes wrong.

## A graph that turns round {#sec:sul-stiff}

How badly a liquid runs is its viscosity, $\eta$, which you met with the glass in @mod:sil-pane. Water has about 0.001 Pa s. @fig:sul-stiffness has the numbers for sulfur, measured in the 1940s [@theilig1982].

::: figure fig:sul-stiffness {fig=i1-10-stiffness-over-heat width=1}
The viscosity of liquid sulfur. One step up is a factor of ten. The points are measured. Between 159 and 163 °C the table has none, so the line there is a dotted guess.
:::

Read it from left to right. From 116 to 154 °C the viscosity falls from 0.012 to 0.0066 Pa s. At 163 °C it is 12, and at 188 °C it is 93 Pa s, fourteen thousand times the lowest value. Then it falls again, and at 316 °C it is 1.8. The colour changes too, from yellow over orange to a deep red.

What could a molecule do to make a liquid stiff? Think of a bowl of peas, and then of a bowl of long noodles.

## The rings open {#sec:sul-open}

@fig:sul-rings-to-chains shows the usual answer, and @fig:sul-stiffness shows its effect. In the yellow liquid there are rings of eight, and they slide past each other. When it gets hot, one ring opens. It is now a short chain with two free ends. A free end can do something that a closed ring cannot: it takes hold of the next ring, opens it, and adds its eight atoms. The chain is longer now and it still has two free ends. So it goes on.

::: figure fig:sul-rings-to-chains {fig=i1-10-rings-open-to-chains width=1 interactive=heat-the-sulfur}
Liquid sulfur at 140, 190 and 300 °C, drawn. Rings, then rings with long chains between them, then more chains that are shorter. On the website you move the temperature. The number of chains and their length are not to scale: a real one at 190 °C has hundreds of thousands of atoms.
:::

Long chains lie across each other like noodles. If you want to move one, you must pull it out from among many others. That is the stiffness.

How long are they? A theory from the 1950s and 1960s, fitted to measurements, gives the mean length [@theilig1982]. At 450 K, that is 177 °C, a mean chain has 113,900 rings in it, or 911,000 atoms. Stretched out, it would be about a tenth of a millimetre long, like the edge of a sheet of paper. For a molecule this is enormous.

And yet these chains come from few openings. At this temperature about one sixth of the sulfur is in chains (you will compute this below). Divide by the length, and you find that of a million rings only one or two have opened by themselves. All the others were taken in.

## Why heat makes chains {#sec:sul-entropy}

Heat breaks things. That a hot liquid *builds* molecules of a million atoms sounds wrong. To see why it does, write down one step:
$$ \text{chain of } n \text{ rings} + \ce{S8} \rightleftharpoons \text{chain of } n + 1 \text{ rings}. $$ {#eq:sul-one-more}

Count the bonds. One bond of the ring opens, and one new bond closes at the end of the chain. The number stays the same. So the energy of this step is small, and the table of lengths tells you how small: about 16 kJ for one mole of rings, uphill. It is a rough number. Other pairs of rows from the same table give 15 to 18.

And the entropy? A closed ring has few shapes. In a chain each bond can twist, and the eight atoms can lie in many more ways. So the entropy rises. Energy says ring, entropy says chain, and the temperature decides, as with the two tins in @sec:sil-tin-balance.

::: model mod:sul-ring-chain (Rings and chains in balance) {lean="none: a model for an estimate"}
Taking one more ring into a chain costs the enthalpy $\Delta H$ and brings the entropy $\Delta S$, both for one mole of rings and both the same for every length. There is a *floor temperature* $T_\mathrm{f} = \Delta H/\Delta S$. Below it chains stay few and short. Above it they grow until the share of sulfur that is left in rings is
$$ r = \mathrm{e}^{\,\Delta G/(RT)}, \qquad \Delta G = \Delta H - T\,\Delta S. $$ {#eq:sul-ring-share}
**What we leave out.** All rings have eight atoms here, and short chains are not counted. $\Delta H$ and $\Delta S$ do not change with temperature.
:::

Where does @eq:sul-ring-share come from? In balance the constant of @eq:sul-one-more is $K = \mathrm{e}^{-\Delta G/(RT)}$. Chains with $n$ and with $n + 1$ rings are nearly equally common, since the chains are so long. Their amounts cancel in $K$, and only the rings stay below the line: $K = 1/r$. Below the floor $r$ would come out larger than 1. That cannot be, so there all sulfur stays in rings and the chains do not grow.

::: example ex:sul-floor (How much is in chains at 200 °C?)
The liquid begins to stiffen at 159 °C, or 432 K. With $\Delta H = 16.0$ kJ/mol the entropy of one step is
$$ \Delta S = \frac{\Delta H}{T_\mathrm{f}} = \frac{16000}{432} = \qty{37.0}{}\ \text{J/(mol K)}. $$
At 200 °C, or 473 K, one step has
<!-- chb:allow N007 the energies are printed in this block and in the text before it; the volume names no table of its own -->
$$ \Delta G = 16000 - 473 \times \qty{37.0}{} = \qty{-1500}{J/mol}, $$
$$ r = \mathrm{e}^{-1500/(\qty{8.314}{} \times 473)} = \mathrm{e}^{-\qty{0.381}{}} = \qty{0.68}{}. $$
So 68 percent of the sulfur is still in rings and 32 percent in chains. A third of the liquid as noodles is enough to make it stiff.
:::

::: figure fig:sul-why-chains-win {fig=i1-10-why-chains-win width=0.9}
The Gibbs energy of taking one more ring into a chain. The line crosses zero at 432 K. Left of it rings win, right of it chains. Computed from the model.
:::

Such a floor is a strange thing. Most long molecules that you know, those of a plastic bag for example, fall into small pieces when it gets *too hot*. Sulfur makes its long molecules only when it is *hot enough*.

## And why it runs again {#sec:sul-runs-again}

Above 188 °C the share in chains still grows, and yet the liquid gets thinner. Look at the length. To open the first bond of a ring costs a great deal, much more than one step of @eq:sul-one-more, so heat helps here most of all. The hotter it is, the more rings open by themselves. More beginnings mean more chains, and each gets fewer rings. The table has 113,900 rings in a chain at 450 K, 46,000 at 490 K and 5,750 at 580 K. Short noodles slide.

With the chains come small pieces of three, four and five atoms. The red colour of the hot liquid comes from them [@theilig1982]. In pure sulfur you see it only above 250 °C. Most sulfur has traces of other substances in it, and these make it brown and dark much earlier.

::: figure fig:sul-red {fig=i1-10-who-makes-it-red width=0.95}
What is in the liquid and what you see. Rings are yellow. The small pieces $\ce{S3}$, $\ce{S4}$ and $\ce{S5}$ take away the other colours, and the liquid looks red. The drawing shows who is there and not how many.
:::

If the hot liquid is cooled fast, the chains have no time to go back. What a laboratory gets then is called *plastic sulfur*. It is soft like rubber, and a fresh thread of it can be pulled to more than ten times its length [@theilig1982]. It does not last. The chains end one by one, the rings come back, and the thread turns yellow and brittle. This is a thing for trained people at a hood, for the reason that you read at the start.

::: figure fig:sul-plastic {fig=i1-10-plastic-sulfur width=0.95}
Plastic sulfur, drawn. Fresh, it is a tangle of chains that can be stretched. Later the rings are back, and what was a rubber is a yellow, brittle solid.
:::

::: misconception mis:sul-atoms (Melting makes atoms)
*"When sulfur melts, the molecules break up into atoms, and that is why it flows."* The idea that melting or boiling breaks the bonds in a molecule is common. In a study with learners in grades 11 to 13 it was the most frequent wrong idea about boiling [@schmidt2009].

Look at the prices. One mole of single sulfur atoms costs 279 kJ. A hot plate has nothing like it to give at 115 °C. In the yellow liquid of @sec:sul-open there are rings. What lets go in melting is the weak hold *between* them. Bonds open much later, at 159 °C, and what forms then is not smaller but larger.
:::

::: figure fig:sul-misconception-atoms {fig=i1-10-misconception-melts-to-atoms width=0.95}
What melting does. Left, the wrong picture: a liquid of single atoms. Right, the better one: the rings have left their places and are still rings.
:::

A word of honesty about the yellow liquid. Older work says that at least 94 percent of its atoms sit in whole rings of eight. In 2026 three physicists read it from X-rays and found about 67 percent near the melting point, with an error of 9, and the rest in open pieces of about five atoms [@benmore2026]. If they are right, our picture of the thin liquid needs a repair. The stiff part stays as it is. Nobody has settled it yet.

::: figure fig:sul-check-tube {fig=i1-10-check-hold-the-tube width=0.95}
For the check: four closed tubes, one minute after they were turned over in a laboratory. In two of them the gas is still on its way up through the liquid. Computed for a tube 1 cm wide, and drawn.
:::

::: check chk:the-liquid-that-stiffens
1. The tubes in @fig:sul-check-tube have 130, 170, 188 and 310 °C, in another order. Which is which? For two of them you need the colour.
2. Why does one step of @eq:sul-one-more cost only 16 kJ/mol, when a bond between two sulfur atoms costs 266?
3. At 440 K the model gives 8 percent in chains. At 430 K it gives none. What happens to the viscosity between the two?
4. Somebody adds a little of a substance that closes the free ends of chains. Will the hot liquid be stiffer or thinner?
:::

Sulfur holds sulfur well. Oxygen holds oxygen well only when it has a double bond. What becomes of the places where nature has put a single bond between two oxygen atoms?
