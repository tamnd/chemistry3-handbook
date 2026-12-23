---
title: Skins, mixtures and four solids
---

A glass is full to the brim, and still there is room. Drop by drop the water rises above the rim and stands there as a flat dome. Something keeps it from running over, as if the water had a skin. Take a sample from the top, and it is water like all the rest. So what is the skin made of?

## A side without neighbours

A molecule far below the surface of the water has neighbours on all sides, and they pull it in all directions. A molecule at the top has them only beside it and below. Above it is the thin crowd of the air. Look at the two marked molecules in @fig:sti-skin-of-water.

::: figure fig:sti-skin-of-water {fig=p1-14-skin-of-water width=1}
Left: a molecule inside the water and one at its surface, with the pulls of their nearest neighbours. Right: one cubic centimetre as a cube and as a ball. The ball has 19 percent less surface.
:::

The one at the top lacks some of its neighbours, so it lacks some of the energy that the others have gained. To make more surface, you must bring molecules up from the inside, and each of them has to leave neighbours behind. That costs energy. It does not cost energy to stay there. The skin is no other substance. It is a price for each square centimetre.

::: definition def:sti-surface-tension (Surface tension) {lean="none: a definition of a measured quantity"}
The **surface tension** of a liquid is the energy that it takes to make its surface larger, divided by the added area. The temperature stays the same. The unit is \qty{1}{J/m^2} = \qty{1}{N/m}.
:::

The second form of the unit says the same in another way. The surface pulls at each metre of its edge with so many newtons.

| Liquid at 25 °C | Surface tension in mJ/m² | What holds the molecules |
| --- | --- | --- |
| hexane, $\ce{C6H14}$ | 17.9 | clouds that lean |
| methanol, $\ce{CH3OH}$ | 22.2 | clouds, and one hydrogen bond for each molecule |
| water, $\ce{H2O}$ | 72.0 | clouds, and two hydrogen bonds for each molecule |

Table: Three liquids and the price of their surface [@webbook2026]. The molecule of water is the smallest, and its surface costs the most.

Methanol costs hardly more than hexane, in spite of its hydrogen bond. Its molecules can turn at the surface, so that the $\ce{CH3}$ end looks out and the $\ce{OH}$ end stays in touch with the others. You see it in @fig:sti-lawn-of-chains on the left. A molecule of water has no such end. Whichever way it turns, it loses something.

::: figure fig:sti-lawn-of-chains {fig=p1-14-lawn-of-chains width=1}
Two surfaces, with air above. (a) Methanol turns its $\ce{CH3}$ ends (grey) to the air. (b) Soap on water. The heads with the minus charge stay in the water, and the chains stand in the air. The places were chosen by hand and are too neat: real chains are longer, and they lean and bend.
:::

::: example ex:sti-surface-molecule (The price for one molecule)
How much does it cost to bring one molecule of water to the surface?

*The area.* At 25 °C a mole of water fills 18.07 cm³. One molecule has the share
$$ \frac{\qty{18.07e-6}{m^3/mol}}{\qty{6.022e23}{mol^{-1}}} = \qty{3.00e-29}{m^3}. $$
A cube of this volume has the edge 0.311 nm, and one face of it has $\qty{9.66e-20}{m^2}$.

*The energy.* This area costs $0.07197 \times \qty{9.66e-20}{J} = \qty{6.95e-21}{J}$, or 4.2 kJ for one mole of molecules.

*The test.* To take a molecule out of the liquid altogether costs 44.0 kJ/mol at this temperature [@webbook2026]. The way to the surface costs a tenth of that. The order is right: a molecule at the top has lost some of its neighbours, and by far not all of them.
:::

Now the shapes follow. A liquid that is left to itself goes to the state with the least surface, and for a given volume that is a ball. So a small drop of rain is round. A large drop on a table is flat, because there its weight counts more. And the dome on the glass can stand because it would need more surface to run down over the rim.

One drop of soap ends all this. A molecule of soap has two ends. One carries a charge, and water holds it well. The other one is a chain like that of hexane, and water holds it badly. These molecules gather at the surface with their chains in the air. The top is then no longer water but a lawn of chains, as in @fig:sti-lawn-of-chains on the right, and it costs much less.

## Like with like

Oil and water do not mix. People say that they push each other away. But that cannot be, for each cloud pulls on every other cloud. A drop of oil even hangs on to the water that it touches. What keeps them apart, then?

Follow one molecule of oil that goes into the water. It needs a hole. The molecules of water around the hole have a neighbour now that neither gives nor takes a hydrogen bond. Either they lose bonds, or they turn so that they keep them with the others. @fig:sti-like-with-like shows the water side by side with its two guests.

::: figure fig:sti-like-with-like {fig=p1-14-like-with-like width=1}
Left: oil (chains of grey balls) and water stay apart, and only at the border do they touch. Right: ethanol in water. Its $\ce{OH}$ end gives and takes hydrogen bonds (dashed) as water does. The places were chosen by hand.
:::

The first way costs energy. The second one costs freedom, since the molecules at the hole may no longer turn as they like. At room temperature this second price is the larger one for a small molecule of oil, and volume P3 will show how to count it. In both cases the reason is the same: water holds water so well. The oil is not pushed out. It is left out.

With ethanol there is no such trouble. Its $\ce{OH}$ end offers a hand and two hooks, and the water loses next to nothing. So the two mix in any ratio. Sugar has eight $\ce{OH}$ groups on each molecule, and it dissolves in tea. Hexane and wax have only clouds to offer each other, and they mix well too. This gives the old rule: *like dissolves like*. Read "like" as "held by the same kind of pull".

And salt? Its ions carry whole charges, and there is nothing like that in water. But a whole charge pulls a dipole much harder than a second dipole does.

::: example ex:sti-ion-in-water (A whole charge beside a dipole)
A dipole with the charges $+q$ and $-q$ at the distance $d$ points with its minus side at a positive ion with the charge $e$. The middle of the dipole is at the distance $r$. Two pairs of charges count, one that pulls and one that pushes:
$$ E = -\frac{k\,e\,q}{r - d/2} + \frac{k\,e\,q}{r + d/2} = -\frac{k\,e\,qd}{r^2 - d^2/4} \approx -\frac{k\,e\mu}{r^2}. $$
In the last step $\mu = qd$, and $d$ is small beside $r$. Take $\mu = 1.85$ D and $r = \qty{300}{pm}$, as for the two molecules of water in @sec:poles-that-turn. Two whole charges at 100 pm have 1389 kJ/mol, and 4.80 D is one whole charge at 100 pm. So
$$ E = -\qty{1389}{kJ/mol} \times \frac{\qty{1.85}{}/\qty{4.80}{}}{\qty{3.00}{}^2} = \qty{-59}{kJ/mol}. $$
Two dipoles of water at this distance have $-15.3$ kJ/mol. The ion pulls four times as hard. A small ion lets the water come nearer than 300 pm, and then it is even more.
:::

Several molecules of water find room around one ion, each with the right side toward it. @fig:sti-ion-in-water shows this for the two ions of table salt. Together they can pay for the bonds of the crystal. Whether they pay enough differs from salt to salt. Table salt dissolves well. Chalk is made of ions too, and hardly any of it goes into the water. Our rule cannot say why. Volume P2 measures how much dissolves.

::: figure fig:sti-ion-in-water {fig=p1-14-ion-in-water width=1}
A flat cut through salt water, with places chosen by hand. (a) A sodium ion: the oxygen atoms, which carry the minus side, turn to it. (b) A chloride ion: each neighbour turns a hydrogen to it. More molecules sit in front of the cut and behind it.
:::

## Four solids, four kinds of glue

On your table lie an ice cube, a crystal of salt, a copper wire and a grain of sand. They are all solid, so in all of them the particles stay in their places. But what holds them there is not the same. You know three of the answers from Chapter 9. The fourth is this chapter. @fig:sti-four-solids has one cut through each of them.

::: figure fig:sti-four-solids {fig=p1-14-four-solids width=1}
A cut through four solids. Ice: whole molecules, held by hydrogen bonds. Salt: ions, held by their charges. Copper: cores in a pool of electrons. Sand, which is quartz: a net of shared pairs from edge to edge. The cuts through ice and quartz are flat, so the fourth neighbour of each molecule and the fourth bond of each silicon are missing.
:::

| Question | Ice | Salt | Copper | Quartz |
| --- | --- | --- | --- | --- |
| What is at the places? | molecules | ions | cores | atoms |
| What holds them? | hydrogen bonds and clouds | opposite charges | shared pool of electrons | shared pairs |
| When does it melt? | 0 °C | 801 °C | 1083 °C | 1610 °C |
| What does a blow do? | splits it | splits it | bends it | splits it |
| Does the solid conduct? | no | no | yes | no |
| Does the melt conduct? | no | yes | yes | no |

Table: Four solids. Melting points of copper and quartz from [@rossini1952, pp. 629 and 674], of salt from [@linstrom2026]. "No" means that a lamp in the circuit stays dark.

Look at the row of the melting points, and ask what has to give way. In ice, only the pulls *between* molecules. In the other three there are no molecules, so the strong bonds have to let go themselves. A solid of molecules is called a molecular solid, and it is the soft one of the four. If its molecules cannot make hydrogen bonds, it often melts far below 0 °C.

This settles a question from Chapter 9. Carbon dioxide and quartz, $\ce{CO2}$ and $\ce{SiO2}$, stand close together on the map of bonds, and both have strong polar bonds. One is a gas, the other a stone. In quartz the strong bonds go on from atom to atom through the whole grain (@fig:bon-network-solids). In $\ce{CO2}$ they end after three atoms, as you see in @fig:sti-carbon-dioxide-against-quartz. The next molecule is held by weak pulls only. Solid $\ce{CO2}$ turns into gas at $-78.5$ °C, for 25.2 kJ/mol [@rossini1952, p. 585], and not one bond between C and O breaks on the way. How strong a bond is *inside* the molecule says nothing about the melting point. Ask how far the bonds reach.

::: figure fig:sti-carbon-dioxide-against-quartz {fig=p1-14-carbon-dioxide-against-quartz width=1}
Flat cuts, not to scale. (a) In solid carbon dioxide each molecule ends after three atoms, and only weak pulls act over the free room between them. (b) In quartz you can walk from any atom to any other one along strong bonds. The cut is flat, so the fourth bond of each silicon is missing.
:::

## Which one is it?

A jar with a white powder stands in a laboratory, and its label has fallen off. Nobody there would taste it. But to say what holds the powder together, a chemist does not even need its formula. Three questions are enough for a first answer, and @fig:sti-four-solids-table puts them in order.

::: figure fig:sti-four-solids-table {fig=p1-14-four-solids-table width=1}
Three questions that sort the solids. Begin at the left. The border of 300 °C is a rule of thumb and no law.
:::

::: example ex:sti-three-powders (A test on paper)
Three white solids melt at 80, 801 and 1610 °C. None conducts a current when it is solid. The melt of the second one conducts, and the other two melts do not. What are they made of?

None of them is a metal, because the solids do not conduct. The second one has charges that can walk in the melt, so it is made of ions. The first one melts low and its melt has no charges: molecules. The third one needs 1610 °C and has no charges either: a net of shared pairs.

*Where is the doubt?* In the first one. The melting point tells you that the pulls are weak. It does not tell you which of them act.
:::

Do not trust the questions blindly. Graphite conducts, and it is no metal: its atoms form nets in layers, and some electrons can walk along a layer. Silicon conducts a little. Some salts melt below 100 °C, because their ions are large and clumsy. And sugar turns brown and falls apart when it melts, so its melt tells you little. When an answer is odd, ask one more question before you choose.

::: check chk:liquids-and-four-solids
1. A drop of water on clean glass spreads out. On glass with a thin layer of wax it stands nearly as a ball. What does this tell you about the pull of glass and the pull of wax on water?
2. Two drops of water touch and become one. Does the surface become larger or smaller? What happens to the energy?
3. Vitamin A has a long chain of carbon and hydrogen with one $\ce{OH}$ group at its end. Vitamin C is a small molecule with four $\ce{OH}$ groups. Which one gathers in the fat of the body, and which one goes into the water?
4. White phosphorus is made of molecules $\ce{P4}$. In red phosphorus the same atoms are joined to a net. Which form melts at the lower temperature, and why?
5. A friend says: "Diamond is hard because its molecules hold each other so strongly." Correct the sentence.
:::
