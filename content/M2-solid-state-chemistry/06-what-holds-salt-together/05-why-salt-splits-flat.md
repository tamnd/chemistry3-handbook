---
title: Why Salt Splits Flat
---

## Two halves and a gap {#sec:hld-two-halves}

A grain of salt breaks into boxes, and glass does not (@sec:cub-what-breaks). The splinters have flat faces, and the faces are $(100)$. Mineral collectors have a word for this.

::: definition def:hld-cleavage (Cleavage) {lean="none: a definition, with nothing to prove"}
**Cleavage** is the splitting of a crystal along flat planes of its lattice. A crystal can have one such family of planes, or several, or none.
:::

Salt has three planes at right angles, fluorite has four like the faces of an octahedron, and mica has one [@wikipediacleavage2026]. Glass has none, for it has no planes. Why these planes and no others?

Do it on paper. Cut the crystal between two layers $(100)$ and lift the upper half straight up. What did the lower half feel of the upper one? You know the answer from @ex:hld-layers: almost nothing beyond the next layer. For the ion at the cut it is 0.067 of $C/r_0$, about 33 kJ/mol. Over all layers and with the push and the clouds, the two halves hold each other with 20 kJ for each mole of ions in the face.

::: figure fig:hld-halves {fig=m2-06-halves-apart width=1}
Two halves of salt and the gap between them. The energy is for one mole of ions in the face, computed with stiff halves. At a gap of 141 pm, half a step, three quarters of the energy is paid.
:::

Compare this with the 787 kJ/mol of the whole crystal. The ions keep most of their pull, for it comes from their own layer. The cut only takes the small rest. And it is over quickly: when the halves are one step apart, there is little left to pull them back.

::: example ex:hld-split (The price of one square centimetre)
One mole of ions in a $(100)$ face covers $N_\mathrm{A}r_0^2 = \qty{47890}{m^2}$. The cut costs 20.3 kJ for these ions and makes two faces, one above and one below. For each square metre of new face it is
$$ \frac{\qty{20300}{J}}{2 \times \qty{47890}{m^2}} = \qty{0.21}{J/m^2}. $$

Somebody has measured it. In vacuum at 77 K the cost was 0.283 J/m² [@gutshall1965]. Our stiff halves give three quarters of it, which is fair for so simple a picture.

Now a face of 1 cm². With the measured value the two new faces cost
$$ 2 \times 0.283 \times 10^{-4} = \qty{5.7e-5}{J}. $$
This energy lifts one gram by 6 mm. A strong crystal splits for a tiny price, if the force gets to work at one line of ions after the other.
:::

In a real split much more energy goes into sound, heat and splinters. The number is the least price, not the usual one.

## One step aside {#sec:hld-one-step-aside}

A knock does not pull the halves apart. It pushes one of them sideways. Let the upper half slide along the cut, and keep the height.

::: figure fig:hld-aside {fig=m2-06-one-step-aside width=1 interactive=one-step-aside}
The upper half of salt has slid by one step. The energy goes from −20 to +47 kJ for one mole of ions in the face. Slide the half in the moving figure and watch the pairs at the cut.
:::

At the start each plus ion of one half stands over a minus ion of the other. After half a step the pull of the charges is zero. After one full step each plus ion stands over a plus ion. Now the charges push the halves apart, with the same strength with which they pulled before. The push of the clouds is larger too, since two large minus ions now face each other. After two steps everything would be fine again. But the crystal does not get there, because the halves have parted on the way.

In a metal the picture is different.

::: figure fig:hld-metal {fig=m2-06-metal-bends-salt-breaks width=1}
One step aside in (a) a metal and (b) a salt. The yellow ground is the shared electrons. Drawn, not measured.
:::

A metal has one kind of ion in a sea of shared electrons. One step aside, each ion finds the same neighbours as before. Nothing pushes. So a copper wire bends, and salt breaks.

This picture is in every schoolbook, and it is half of the truth. The upper half does not have to keep its height, and it does not slide as one stiff plate. Salt can even slip a little, along other planes, $(110)$, where rows of one sign run along the step. How things bend is the matter of M8.

## Three faces, three prices {#sec:hld-three-faces}

One can cut a crystal in many directions. Why does it choose $(100)$?

::: figure fig:hld-faces {fig=m2-06-faces-and-their-cost width=1}
Three cuts through salt, seen from the side. The farther apart the layers, the less they hold each other. In (b) the ions of the other sign stand before and behind the paper.
:::

- *$(100)$.* The layers are 282 pm apart, and each has both signs. The pull across the cut is 32 kJ for a mole of ions in the face, or 0.34 J/m² for the charges by themselves.
- *$(110)$.* Both signs again, but the layers are only 199 pm apart. So the next layer is felt more strongly. The charges cost 0.65 J/m², about double.
- *$(111)$.* The layers have one sign each. After the cut, one half shows a face full of plus ions and the other one full of minus ions. Two charged plates pull each other over long distances, and the price does not end after one step. It grows with the gap.

::: law law:hld-where-it-splits (Where an ionic crystal likes to split) {lean="none: a rule of experience with a reason, not a theorem"}
An ionic crystal likes to split between flat layers that carry no charge and lie far apart. It avoids a cut that leaves a plus face opposite a minus face.
:::

This is a rule with a reason, not a law without exceptions. And it speaks about splitting only. Octahedra of salt with $(111)$ faces do grow in some solutions, as @sec:cub-what-sits-on-a-plane told. A face that stays in contact with water or with foreign ions can cover its charge.

What about magnesia? It has the pattern of salt, so it splits like salt. Its charges are double and its ions closer. Measured, the split costs 1.30 J/m² [@gutshall1965], 4.6 times as much as in salt.

::: check chk:why-salt-splits-flat
In fluorite, $\ce{CaF2}$, layers of calcium and of fluoride follow each other along the direction to a corner of the cell: F, Ca, F, then F, Ca, F, and so on. @fig:hld-check-splits shows three cuts.

1. At which cut does the crystal split? Use the charge of the pieces.
2. Which kind of ion then covers both new faces?
:::

::: figure fig:hld-check-splits {fig=m2-06-check-where-it-splits width=1}
Layers of fluorite from the side, and three places to cut.
:::
