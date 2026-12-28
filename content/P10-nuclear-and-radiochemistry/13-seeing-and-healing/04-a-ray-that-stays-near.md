---
title: A Ray That Stays Near
---

For a picture the photon must leave the body. For a treatment the opposite is wanted: the energy should stay where the atom is. What kind of ray does that, and how does the atom get there?

## A cage, a chain and an address {#sec:pet-address}

Lutetium is a metal. As a bare ion it would go wherever the blood carries it. So chemists put it into a molecule of three parts.

::: figure fig:pet-cage-chain-address {fig=p10-13-cage-chain-address width=1}
Cage, chain and address. The cage holds the metal with four nitrogen atoms (blue) and four oxygen atoms (red). The address fits a protein that sits on many cells of a tumour and on few others.
:::

*The cage* has eight arms, and Chapter 10 tells why they hold so well. *The address* is a small molecule that fits into a pocket of one protein. *The chain* keeps the two apart, so that the large cage does not disturb the fit.

The protein of our example is called PSMA. Cells of most prostate cancers carry up to 1,000 times more of it than healthy cells of the prostate [@emmett2017]. When a molecule has bound to it, the cell takes both in. So the metal gets into the cell.

But an address is never perfect. Cells of the kidney, of the salivary glands and of the small intestine carry this protein, too. And in 5 to 10 percent of the men with this cancer the tumour does not have it [@emmett2017]. For them the molecule does not find anything.

## How far a ray goes in tissue {#sec:pet-short-way}

::: figure fig:pet-short-way-in-tissue {fig=p10-13-short-way-in-tissue width=1}
Ways in tissue, all on one scale. Thick: the mean. Thin: up to the longest one. A cell is drawn 0.03 mm wide. At this scale half of the photons run on for more than 1.7 metres.
:::

The electrons of lutetium-177 go 0.28 mm in the mean and at most 1.8 mm [@sjogreengleisner2022]. Those of yttrium-90 have more energy and go 3.6 mm. Alpha particles go 0.04 to 0.1 mm, which is one to three cells [@salih2022].

What does an electron do on its way? It knocks other electrons out of molecules, as Chapter 5 shows. The mean electron of lutetium-177 has 147 keV [@sjogreengleisner2022]. A bond between two carbon atoms holds with 3.6 eV. So one electron has the energy of 41,000 bonds, and it leaves it along a quarter of a millimetre. If a knock hits the DNA of a cell, one strand can break, or both. A cell repairs a single break well and a double one badly. A cell that is hurt too often cannot divide any more. An alpha particle leaves its energy on a much shorter way, so its breaks lie close together, and the repair fails more often [@salih2022].

Healthy cells are hurt in the same way. *The ray does not know what a tumour is.* All of the choice lies in the address and in the short way.

## The neighbours help {#sec:pet-neighbours}

In a tumour not every cell carries the address. Are those without it safe? Not all of them.

::: figure fig:pet-many-hits {fig=p10-13-many-hits-from-around width=1}
A lump of 0.4 mm, cut through. Seven of ten cells carry the address. Sixty atoms of lutetium-177 have decayed in them. The red cell has no address, and four electrons passed it all the same. Simulated in a flat picture, with straight ways of 0.28 mm. Real ways are crooked.
:::

The cells in this lump are 0.02 mm wide, so the mean electron crosses 14 of them. It does not ask which of them has the protein. So a cell can be hit from its neighbours. This is an advantage of the electron over the alpha particle in a large lump. In a small one it is a loss. Look at the edge of @fig:pet-many-hits: many ways end outside of the lump, where they do no good and may do harm.

So the way of the ray should fit the size of the target. For one cell in the blood the way of an electron is far too long. For a lump of a centimetre the way of an alpha particle is short, and each cell needs its own hit.

## One address, two tasks {#sec:pet-two-tasks}

Now comes the best part. The address does not care which metal sits in the cage.

::: figure fig:pet-two-tasks {fig=p10-13-same-address-two-tasks width=1}
The same address with two metals. Gallium-68 gives a picture and is gone on the same day. Lutetium-177 gives short electrons for days.
:::

First the cage holds gallium-68, which sends out positrons. The picture shows where the address was found. If the tumour is dark in it, the treatment would not find the tumour either, and one knows that *before*. If it is bright, the same address can carry lutetium-177. *We see what we treat, and we treat what we saw.*

Lutetium-177 even reports for itself. In 10 of 100 decays it also sends out a photon of 208 keV, and in 6 one of 113 keV [@sjogreengleisner2022]. Some of them leave the body, and a camera can see in which places the metal is.

## Two ways of loss {#sec:pet-two-ways-of-loss}

An atom of lutetium-177 in a kidney can leave in two ways. It can decay, or the body can carry it out. Both go on at the same time.

::: derivation der:pet-two-ways-of-loss (Two half-times become one) {lean="none: a model of a body as one vessel with a fixed share per hour"}
Take a small time $\mathrm{d}t$. The share $\lambda\,\mathrm{d}t$ of the atoms decays. Let the body carry out the share $\lambda_\mathrm{b}\,\mathrm{d}t$. This is a model: real bodies do it fast at first and more slowly later. Then
$$ \mathrm{d}N = -(\lambda + \lambda_\mathrm{b})\,N\,\mathrm{d}t. $$
This is the law of decay once more, with the sum of the two constants. Each constant is $\ln 2$ over its half-time. We write $t_\mathrm{b}$ for the half-time in the body and $t_\mathrm{eff}$ for both together. After division by $\ln 2$:
$$ \frac{1}{t_\mathrm{eff}} = \frac{1}{t_{1/2}} + \frac{1}{t_\mathrm{b}}. $$ {#eq:pet-two-ways-of-loss}

*Check at the ends.* If the body keeps everything, $t_\mathrm{b}$ is endless and $t_\mathrm{eff} = t_{1/2}$. If both are equal, $t_\mathrm{eff}$ is half of each. It is always shorter than the shorter one.
:::

::: example ex:pet-a-week (After a week)
The half-life of lutetium-177 is 6.64 days. What share is left after one week and after four, if nothing leaves the body? In the kidneys the time for both ways together is about 55 hours, with large differences between people [@sjogreengleisner2022]. What is the half-time of the body, and what is left there after a week?

*Decay only.* After 7 days it is $2^{-7/6.64} = 0.48$, and after 28 days $2^{-28/6.64} = 0.054$. So 48 percent and 5 percent are left.

*The body.* Read @eq:pet-two-ways-of-loss backwards. In hours, 6.64 days are 159:
$$ \frac{1}{t_\mathrm{b}} = \frac{1}{55} - \frac{1}{159} = \qty{0.0119}{}\ \mathrm{h^{-1}},\qquad t_\mathrm{b} = \qty{84}{h} = \qty{3.5}{}\ \text{days}. $$

*After a week in the kidneys.* A week has 168 hours, and $2^{-168/55} = 0.12$.

*Check.* The two shares multiply, for an atom must escape both ways. Decay leaves 0.48, and the body $2^{-7/3.5} = 0.25$. The product is 0.12.
:::

::: figure fig:pet-where-it-leaves {fig=p10-13-where-it-leaves width=1}
Decay, the body, and both together, for the numbers of @ex:pet-a-week. After seven days 48, 25 and 12 percent are left.
:::

A good molecule leaves the kidney fast and stays in the tumour. Then most atoms in the tumour decay there, and most of those in the kidney leave before they decay. Here chemists can do a lot: they change the chain or the address until the two times are far apart.

::: figure fig:pet-which-ray {fig=p10-13-check-which-ray-for-what width=1}
Three invented nuclides and three tasks for @chk:pet-which-ray.
:::

::: check chk:pet-which-ray
1. Which nuclide in @fig:pet-which-ray goes with which task? Give one reason each.
2. Why can nuclide Z not give a picture?
3. A molecule leaves the body with a half-time of 6 hours, and its nuclide has a half-life of 6 hours. What share is left after 6 hours?
:::
