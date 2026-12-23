---
title: Between the corners
---

You have met three bonds: a pair that two atoms share, ions that pull on each other, and a pool for all. For each one we chose an example that makes it look simple: $\ce{H2}$, salt, copper.

Now take hydrogen chloride, $\ce{HCl}$. The two atoms share a pair of electrons, as in $\ce{H2}$. But chlorine holds electrons more strongly than hydrogen does. So who gets the pair? Is this a shared pair, or has hydrogen given its electron away?

## A pair with a slope {#sec:bon-tug}

@fig:bon-shared-pair shows the calculated clouds of three molecules. In $\ce{H2}$ the two sides are equal. They must be, because the two atoms are. In $\ce{NaCl}$ there are two round parts with a waist between them. Nearly all the outer electrons are around chlorine, and sodium is a small dense core. $\ce{HCl}$ is between them. The cloud goes round both nuclei, so the pair is shared, and it leans to the chlorine side.

::: figure fig:bon-shared-pair {fig=p1-09-shared-pair width=1}
The clouds of three molecules, cut through both nuclei. Each line joins places with equal density, and the lines have the same values in all three pictures. Calculated, with the nuclei at their measured distances.
:::

A bond of this kind is a **polar bond**: the pair is shared, and one side has the larger part of it. That side is a little negative and the other side a little positive. We write $\delta^-$ and $\delta^+$ for "a little". The small letter delta gives no amount. Can you measure the amount?

## How large is the share? {#sec:bon-share}

A molecule with a positive and a negative end turns in an electric field, and that can be measured in the gas. The result is the [dipole moment]{.idx}: the charge at the ends times the distance between them. Chapter 11 works with it. Here you need one number. If one whole elementary charge sits 100 pm from its opposite, the dipole moment is 4.803 debye, written D.

This gives a test. Suppose that the electron had moved over completely. Then the dipole moment would be one whole charge times the bond length. Compare the measured value with this one, and you have the share.

::: example ex:bon-share (Two shares of a charge)
*Hydrogen chloride.* The bond length is 127.5 pm. One whole charge at each nucleus would give
$$ \qty{4.803}{}\ \text{debye} \times \frac{\qty{127.5}{}}{100} = \qty{6.12}{}\ \text{debye}. $$
The measured value is 1.08 D [@nelson1967]. The share is $1.08/6.12 = 0.18$, so 18 percent of a charge has moved.

*Sodium chloride in the gas.* The length is 236.1 pm, and one whole charge would give 11.34 D. Measured are 9.00 D. The share is $9.00/11.34 = 0.79$, so 79 percent has moved.
:::

The share is a part of a length, and you can draw it. @fig:bon-dipole-ruler does this for both molecules.

::: figure fig:bon-dipole-ruler {fig=p1-09-dipole-ruler width=1}
The share of a charge as a part of a bar. Each bar is as long as the bond above it and stands for one whole charge at each nucleus. The coloured part is the measured dipole moment.
:::

So even in $\ce{NaCl}$, the best-known ionic substance, the count does not come to 100. One reason is easy to see in a picture. The positive ion pulls on the cloud of its neighbour, and the cloud leans back a little. @fig:bon-pull-against-pull puts six molecules on one line.

::: figure fig:bon-pull-against-pull {fig=p1-09-pull-against-pull width=1}
Six molecules on a line from equal shares to one whole charge. The two dots are the shared pair, and their place in the drawing follows the measured share. In $\ce{F2}$ nobody wins. In LiF the pair is almost over the middle of fluorine.
:::

Where on this line does sharing end and giving begin? Look for the place. There is none.

Chemists have a number for the pull of an atom on the electrons of its bonds: the [electronegativity]{.idx}, $\chi$, from Chapter 8. You may meet the rule that a bond is ionic when the two electronegativities differ by more than some fixed number. @fig:bon-ionic-share tests such rules with 19 molecules. If one of them were a law of nature, the points would jump at that number.

::: figure fig:bon-ionic-share {fig=p1-09-ionic-share width=1}
The share of one whole charge against the difference of the electronegativities, for 19 molecules in the gas. Shares from measured dipole moments [@nelson1967] and bond lengths [@linstrom2026], electronegativities from [@tantardini2021]. The five points without a name are LiBr, LiCl, KBr, KCl and CsCl.
:::

They climb, but they do not jump. They also scatter. TlF and LiF have almost the same difference, and the shares are 42 and 84 percent. In carbon monoxide, CO, hardly any charge seems to have moved, although oxygen pulls much harder than carbon. Chapter 10 comes back to this odd molecule. So a larger difference makes a larger share likely, and no more than that. "Ionic" and "covalent" are names for two ends, as "hot" and "cold" are.

## A map with three corners {#sec:bon-triangle}

A line has room for two kinds of bond. Where does the metal go? In copper the difference is zero, the same as in $\ce{Cl2}$, and still the two have little in common. What sets them apart is how *strongly* the atoms hold their electrons. Two chlorine atoms both hold on, so they share a pair. Two copper atoms both hold weakly, so the electrons drift off into the pool.

So we need two numbers for a pair of elements:

- the *mean* of the two electronegativities, for how strongly the electrons are held in all;
- the *difference* of the two, for how unequal the pull is.

Put the mean to the right and the difference upwards, as in @fig:bon-walk-in-the-triangle. All pairs of elements then fall inside a triangle, with caesium and fluorine at the two ends of the base, and caesium fluoride at the top. The figure shows how to find a place without a calculation. Start on the base at the two elements. From the lower one walk up to the right, from the higher one up to the left, each parallel to a side of the triangle. The substance stands where you meet.

One warning before you look. This map uses another scale than @fig:bon-ionic-share, so its numbers are different: the difference for salt was 1.35 there and is 2.09 here. Both are right on their own scale. Never mix two scales.

::: figure fig:bon-walk-in-the-triangle {fig=p1-09-walk-in-the-triangle width=1 interactive=walk-in-the-triangle}
Three walks in the triangle: salt, quartz and copper. An element has only one starting point, so it stays on the base. The dashed lines are the borders of @mod:bon-triangle.
:::

::: model mod:bon-triangle (The triangle of bonding) {lean="none: borders drawn through data, with a zone of doubt"}
Two elements bond in one of three ways, and their electronegativities $\chi$ show which one to expect.

- Both are low: a pool of electrons, the *metallic* corner.
- One is low and one is high: ions, the *ionic* corner.
- Both are high: shared pairs, the *covalent* corner.

On the scale of this section "low" means below 2.10 at the metallic border, and below 1.64 at the ionic border. The borders are zones and not lines, about 0.4 wide. The metallic one is the sharper of the two.
:::

Where do 2.10 and 1.64 come from? Not from a theory. Gordon Sproul took 358 compounds whose bond was known and drew two lines between the groups [@sproul2020]. He did this for 14 scales. The two borders are not equally good. Metals stand apart from the rest on nearly every scale: there is an empty strip, and 2.10 is its middle here. A part of this strip is empty because Sproul left out substances with mixed bonds. In @lab:bon-triangle you draw your own border. Ions and shared pairs overlap on every scale, and 7 to 21 of the compounds stand on the wrong side of the line. So 1.64 is the middle of a zone of doubt. The electronegativities are those of Stepan Batsanov [@batsanov2022], and Sproul drew these two lines for an earlier scale of the same author. The table has no value for hydrogen, so water and $\ce{HCl}$ are missing on our map, @fig:bon-bond-triangle.

::: figure fig:bon-bond-triangle {fig=p1-09-bond-triangle width=1}
Thirty substances on the map. Filled points are metals. C is diamond. Three open points stand in the metallic corner and are not metals: silicon, $\ce{Mg2Si}$ and CsAu.
:::

What is a place on this map good for? It tells you what to expect before you touch the substance.

| Corner | Solid conducts | Melt conducts | Under a blow | Example |
| --- | --- | --- | --- | --- |
| metallic | yes | yes | bends | Cu |
| ionic | no | yes | splits | NaCl |
| covalent | mostly no | mostly no | a net splits, a pile of molecules gives way | diamond, wax |

::: example ex:bon-place-zinc-sulfide (Place a substance and state one doubt)
Zinc sulfide, ZnS, is the main ore of zinc. What kind of solid is it?

The electronegativities are 1.64 for Zn and 2.65 for S. Their mean is $(1.64 + 2.65)/2 = 2.15$ and their difference is $2.65 - 1.64 = 1.01$.

*Is it a metal?* The higher value, 2.65, is far above 2.10. So no: expect a solid that does not conduct like a wire.

*Ions or shared pairs?* The lower value is 1.64, and this is the border itself. The map does not decide.

*The doubt.* You would write: "Not a metal. Between ionic and covalent, and I would need a measurement to say more." That is a complete answer. An honest map has places like this.
:::

## Three points in the wrong corner {#sec:bon-wrong-corner}

Look again at the three open points among the metals. Silicon conducts a little, far less than a metal, and better when it is warm. It is a [semiconductor]{.idx}, and so is $\ce{Mg2Si}$. Both stand close to the border, so they are no great surprise.

The third one is. Caesium gold, CsAu, is made from two metals, and it lies well inside the corner. Yet it is transparent, and its electrons are not free [@jansen2005]. Gold holds on to one more electron so strongly that it takes it from caesium, as chlorine does. The table with its one number for gold does not know this.

There is one more thing that the map cannot know. Diamond and graphite are both carbon, so they have the same point. Diamond is hard, clear and does not conduct. Graphite is soft, black, and does. The map knows *which* atoms you have. It does not know how they are *arranged*. @fig:bon-one-point-two-nets shows the two nets.

::: figure fig:bon-one-point-two-nets {fig=p1-09-one-point-two-nets width=1}
Two crystals of carbon, not to one scale. In diamond each atom has four neighbours at equal distances, on all sides. In graphite it has three near ones in a flat sheet, and the next sheet is far away. The atoms at the rim have more neighbours than the picture shows. Distances in graphite from [@handbookgraphite].
:::

## One row of the table, one walk {#sec:bon-row-of-oxides}

Now keep one partner fixed. Take the elements of the third row, from sodium to chlorine, each with oxygen. In @fig:bon-third-row-oxides the seven oxides walk down along one straight line.

::: figure fig:bon-third-row-oxides {fig=p1-09-third-row-oxides width=1}
The oxides of the third row. The line leads from the ionic region over the border at aluminium oxide to oxygen itself.
:::

At the top stand sodium oxide and magnesium oxide, solids made of ions. Silicon dioxide is quartz, a net of shared pairs. At the lower end, $\ce{Cl2O7}$ is an oily liquid of small molecules. One element of the row after the other holds its electrons more strongly, and the bond with oxygen changes step by step. Nowhere on the walk does one kind of bond switch off and another switch on.

## Strong inside, weak between {#sec:bon-wax}

Quartz and carbon dioxide are neighbours on the map. One is a stone and the other a gas. Both have shared pairs, so what makes the difference? Look at the three solids of @fig:bon-network-solids.

::: figure fig:bon-network-solids {fig=p1-09-network-solids width=1}
Shared pairs in three solids. (a) In diamond each carbon atom has four neighbours, and the net goes on to the surface of the stone. (b) Silica has silicon atoms (light) with one oxygen atom (dark) between each two of them. This is its simplest pattern; quartz has the same links, but twisted. (c) Wax is a pile of long molecules of carbon and hydrogen. Between two molecules there is no shared pair.
:::

Diamond and silica have no molecules at all. The shared pairs go from atom to atom through the whole piece. To break such a solid you have to break strong bonds, so it is hard, and it splits when it gives way. We call it a [network solid]{.idx}.

Candle wax has shared pairs too, and they are no weaker. The C-H and C-C bonds in it are like those in petrol. But they end at the end of each molecule. From one molecule to the next there is only a weak pull. When your nail goes into the wax, the molecules slide past each other, and no shared pair breaks (@fig:bon-nail-in-wax). When wax melts, the molecules come loose and stay whole.

::: figure fig:bon-nail-in-wax {fig=p1-09-nail-in-wax width=1}
A nail in wax, as a drawing. Each zigzag is one molecule, much shorter here than in a candle, and the nail is far too sharp. The molecules move out of the way. Count the corners before and after: every molecule is still whole.
:::

That is the answer to the third question of the opening. The wax gives way because the weak places are *between* its molecules. How strong this weak pull is, and where it comes from, is a question for Chapter 14.

::: check chk:between-the-corners
1. The bond length of HF is 91.7 pm and its dipole moment is 1.82 D. Which share of a whole charge has moved?
2. In $\ce{F2}$ and in copper metal the difference of the electronegativities is zero. Why are the bonds not of the same kind?
3. Place magnesium oxide with the values 1.31 and 3.32. What do you expect of the solid, and of the melt?
4. Someone says: "NaCl is 79 percent ionic, so 79 of 100 molecules are ionic and 21 are covalent." What is wrong here?
5. Wax melts in hot water and diamond does not. Does this show that the C-C bonds in wax are weaker?
:::
