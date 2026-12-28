---
title: The density road
---

The other road upwards does something bold. It lets go of the wave function.

The wave function of ethanol depends on the places of 26 electrons, which are 78 numbers. The density depends on one place, which is three numbers. It says how much of the electrons is there. Is that enough to get the energy?

## One number for each place {#sec:lev-density}

It is enough. Hohenberg and Kohn showed that the density of the lowest state fixes everything else, the energy too [@wikipediadft2026]. There is a rule that takes the whole density and gives back the exact energy.

::: definition def:lev-functional (Density functional) {concept=density-functional lean="none: a naming of a kind of rule"}
A function takes a number and gives a number. A functional takes a whole function and gives a number. A **density functional** takes the density of the electrons at all places and gives an energy.
:::

::: figure fig:lev-density {fig=q2-02-one-number-for-each-place width=1}
Left, the density of the electrons of water, more dots where there is more of it. It comes from the HF run of @ex:lev-water-rounds; close to the nucleus of oxygen it is far larger than the drawing can show. Right, what a functional does with it: it looks at each small box, computes a share of the energy, and adds all boxes.
:::

So where is the catch? Nobody knows the rule. The proof says that it exists, and it does not say how to find it. It is known only for electrons spread evenly in space [@wikipediadft2026]. For molecules one has to guess, and each guess has a name.

Kohn and Sham made the guess smaller [@wikipediadft2026]. They kept orbitals, which give the cost of motion well, as in HF. The pull of the nuclei and the push of the mean clouds are known exactly from the density. What is left is a small part, *exchange and correlation*. Only this part has to be guessed. The rounds stay as they were in @fig:lev-loop, and only the matrix changes.

## Four recipes {#sec:lev-recipes}

How do you guess? You look at each small box of space and use what you know there.

::: figure fig:lev-recipes {fig=q2-02-four-recipes width=1}
Four recipes for the unknown part: what each one looks at, how much it takes from HF, and how many constants of the mixture were fitted.
:::

*LDA* looks only at the density in the box. It takes the energy that evenly spread electrons of this density would have.

*PBE* looks also at the slope: does the density change fast or slowly at this place? Its constants come from conditions that the exact rule must obey, and none was fitted to molecules [@wikipediadft2026].

*B3LYP* takes a share of the exchange from HF. We call this a *hybrid*. Its recipe is a sum of known recipes with three constants [@wikipediahybrid2026],

$$ E_\mathrm{xc} = E^\mathrm{LDA}_\mathrm{x} + a\,(E^\mathrm{HF}_\mathrm{x} - E^\mathrm{LDA}_\mathrm{x}) + b\,(E^\mathrm{B88}_\mathrm{x} - E^\mathrm{LDA}_\mathrm{x}) + E^\mathrm{VWN}_\mathrm{c} + c\,(E^\mathrm{LYP}_\mathrm{c} - E^\mathrm{VWN}_\mathrm{c}) , $$ {#eq:lev-b3lyp}

with $a = 0.20$, $b = 0.72$ and $c = 0.81$. Becke had fitted three such numbers in 1993, mostly to energies that take small molecules apart into atoms, and the mean error for them was 2.4 kcal/mol, about 10 kJ/mol [@becke1993]. The letters B88, VWN and LYP are names of simpler recipes. You can read @eq:lev-b3lyp without knowing them: 20 percent of the exchange is that of HF, and the rest is a mixture.

Why mix at all? An electron does not push itself. In HF this is exact, because the exchange of an electron with itself cancels its push on itself (@law:scf-energy). In LDA and PBE a part of the push on itself stays. A share from HF repairs a share of this error.

*ωB97X-V* goes further. Near an electron it uses a small share of HF, and far from it the whole. A last part looks at two places at once, and this lets it see a pull between clouds that do not touch. It has ten constants, and its authors chose them against a large collection of energies [@mardirossian2014]. The box in our shop holds an older relative of it, ωB97X-D. This one also takes a small share of HF near an electron and the whole far from it. It gets the far pull in another way, as a sum over pairs of atoms [@chai2008]. @sec:lev-repair shows how such a sum works.

::: figure fig:lev-ladder {fig=q2-02-ladder-of-functionals width=0.95}
The ladder of functionals, with our four on it. A step up means that the recipe looks at one thing more. It does not mean that every answer gets better.
:::

@fig:lev-ladder puts them in order. Perdew and Schmidt drew this ladder, from the ground of HF without correlation up to the heaven of exact answers. In a test of 29 functionals on 137 sets of data the order held as a whole, with clear exceptions. And a functional that was good for energies was not always good for waves or for the answer to an electric field [@liang2025]. So a step up is a better bet, not a promise.

## The pull that is missing {#sec:lev-missing-pull}

Two neon atoms attract each other weakly. The clouds do not have to touch: when one cloud leans to the left for a moment, the other one leans with it. This is the dispersion force (@fig:sti-clouds-lean). Which method sees this?

::: figure fig:lev-neon {fig=q2-02-two-neon-far-apart width=1}
Two neon atoms by seven methods: how far the pair lies below two single atoms, in joules per mole, rounded to tens. Each method has the pair at a distance of its own. The set is aug-cc-pVTZ, and the bar of LDA goes far beyond the picture. From the energies in a table of others [@cccbdbenergy2022].
:::

HF gives almost nothing, 20 J/mol, and even this is borrowed: each atom uses the functions of the other one (@def:bas-bsse). B3LYP puts the pair *higher* than two single atoms. CCSD(T), MP2 and ωB97X-D hold the pair with 260 to 450 J/mol. A part of this is borrowed too, because the set is the same.

Look at the recipe, and B3LYP is no surprise. LDA, PBE and B3LYP add up small boxes, and each box knows only what is in it and next to it. Two clouds that do not touch share no box. So nothing in the recipe can feel that they lean together.

But why do LDA and PBE hold the pair, and LDA far too strongly? At this short distance the thin edges of the two clouds overlap. In the shared boxes both recipes find a gain. It is not the pull of leaning clouds, and it ends where the overlap ends. **A valley is no proof that a method knows the far pull.** You have to look into the recipe.

## A repair for the far pull {#sec:lev-repair}

One can add what is missing. For two atoms far apart the pull of leaning clouds goes with $-C_6/R^6$, and the constant $C_6$ can be computed for each pair of atoms. So one adds, for each pair of atoms in the molecule, one such term, and puts a brake on it at short distances, where the functional already does its work.

::: figure fig:lev-repair {fig=q2-02-repair-for-the-far-pull width=1}
What the correction D4 adds: one line for each pair of atoms, strong where atoms are near and weak where they are far. Right, the energy of one pair: at short distances a brake keeps it from growing without end.
:::

The newest form that we name is D4. Its $C_6$ depend on the charge that an atom has in the molecule. For the constants of known pairs its mean error is 3.8 percent [@caldeweyher2019]. The correction costs almost no time, because it needs only the places of the atoms. Bursch and others say that one should always use one, and that it changes the density so little that nobody needs to do the rounds again [@bursch2022].

The hyphen in "B3LYP-D4" is this correction. A paper that says only "B3LYP" for two molecules side by side has left out the pull that holds them.

**Two roads differ in style.** The wave function road has a map: with more lifts and more functions it goes to the exact answer, and you can see how far you have come. The density road is much cheaper, and it has no such end. No one can say which functional is the next better one. You find out only by a test against known answers. This is why this volume measures errors all the time.

::: check chk:lev-pull
1. @fig:lev-pull shows four curves for a pair of argon atoms, without names. Which two curves cannot belong to a method that knows the far pull?
2. How much exchange from HF does B3LYP have? How much does PBE have?
3. Why does the correction D4 cost so little?
:::

::: figure fig:lev-pull {fig=q2-02-check-does-it-see-the-pull width=0.95}
For question 1 of @chk:lev-pull. Four curves, drawn for this question and not computed.
:::
