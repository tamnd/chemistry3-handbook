---
title: Enough Is Not Always
---

What does it cost to pull a methyl group off acetone? Nobody has to pull. The heats of formation of the molecule and of its two pieces have been measured, and the price is their difference.

## A photon as a ticket {#sec:ktn-ticket}

$$\ce{CH3COCH3 -> CH3 + CH3CO}$$

The methyl radical has a heat of formation of 147 kJ/mol, the acetyl radical −12, and acetone −217 [@nistpieces2026]. So the bond costs

$$ 147 + (-12) - (-217) = 352\ \mathrm{kJ/mol}, $$

with a doubt of about 3. Divide 119,627 by this number: light of 340 nm brings as much. Shorter waves bring more.

::: figure fig:ktn-photons-bonds {fig=p9-10-photons-against-bonds width=1}
Energy of a mole of photons on the left, prices of bonds on the right, on one axis. The bond of acetone is computed in the text [@nistpieces2026], Cl-Cl is from [@cox1989], and C-C and C-H are mean values [@wagman1968].
:::

::: law law:ktn-energy-is-a-ticket (The energy is a ticket) {lean="none: a balance of energy with measured heats, and a limit that follows from it"}
One photon can break a bond only if its energy, together with the energy that the warm molecule already has, is at least as large as the energy of the bond:
$$ E_\mathrm{ph} + E_\text{warm} \ge D . $$ {#eq:ktn-ticket}
The condition is *needed*. It is not *enough*.
:::

A ticket lets you into the station. It does not put you on the train. The molecule must first take the photon, and you have met clear plastics that refuse (@sec:mea-paying-is-not-enough). This time we look at a molecule that takes it. What happens then?

::: example ex:ktn-tickets (Four tickets for one bond)
*The question.* Light of 280, 302, 320 and 327.5 nm goes into acetone vapour. How much energy is left when the bond of 352 kJ/mol has been paid? And how often does the bond open?

*The prices.* $119{,}627/280 = 427$. In the same way 302 nm gives 396, 320 nm gives 374 and 327.5 nm gives 365 kJ/mol.

*What is left.* Take 352 away: 75, 44, 22 and 13 kJ/mol. All four photons have enough.

*What was measured.* Yields of whole acetyl radicals without any other gas, from the open archive of the last chapters [@link2025]: 1.07 at 302 nm, 0.11 at 320 nm and 0.05 at 327.5 nm.

*Look back.* The energy of the last three photons differs by 8 percent. The yield differs by a factor of 22.
:::

There is small print, as always. These yields stand on a scale on which light of 248 nm gives 0.37, and other laboratories have other scales (@sec:qyd-shape-and-height). A yield of 1.07 cannot be true. But the *factor* of 22 is the same on each scale, and it is all that we need here.

::: figure fig:ktn-enough {fig=p9-10-enough-is-not-always width=1}
Above: what is left of the photon after the bond of acetone is paid. Below: how many acetyl radicals were found for each photon, on the scale 0.37 [@link2025]. No yield stands at 280 nm, for our archive has no point there.
:::

Now you know the answer to the prediction. With light of 320 nm the bond opens for about one photon of ten (0.11, 0.13 or 0.16 on the three scales), though each of the ten had enough.

## Why does the rest not break? {#sec:ktn-why-not}

Think of the energy in the molecule. It came in as a jump of one electron. Soon it is spread over many shakes and twists of ten atoms. To open one bond, enough of it must come together at *this* bond. When 44 kJ/mol are left over, this happens quickly. When only 13 are left over, it needs luck, and luck needs time. You know this idea from P4, where a gas molecule with much energy fell apart sooner than one with little (@law:alo-lindemann).

And the molecule does not have much time. While it waits, other ways are open. It can give out light. It can change its spin. It can slide back to the ground state, with the energy as shaking and nothing broken. Each way has a rate. Call the rate of the break $k_\mathrm{r}$ and add up the others in $k_\text{else}$. Then the share of the molecules that break is

$$ \Phi = \frac{k_\mathrm{r}}{k_\mathrm{r} + k_\text{else}} . $$ {#eq:ktn-share}

So the yield is the result of a *race*. The energy decides how fast one of the runners is. If you see a yield fall from 1 to 0.05, you do not see energy running short. You see one runner getting slow, while the others run as before.

Does it stop at a sharp edge, then, at 340 nm? No. A molecule at room temperature is not empty. It shakes and turns, and it can add a few kilojoules of its own. In the lab of this chapter you will look for the edge in eleven measured yields.

## A gas that calms {#sec:ktn-gas-calms}

The race can be disturbed from outside. Put helium into the flask. A helium atom has nothing to give and nothing to break. But each time it hits an excited molecule it can carry some energy away as motion.

::: figure fig:ktn-calm {fig=p9-10-a-gas-that-calms width=1 interactive=a-gas-that-calms}
An excited acetone molecule among helium atoms, in four steps. Each hit takes some of the spare energy away. When too little is left, the molecule stays whole, and it comes to rest with the photon's energy spread as heat. The bars are a sketch. In the reader you go from hit to hit.
:::

With helium the other ways get one more rate, $k_\text{hit}$ times the concentration of the gas. Turn @eq:ktn-share upside down, and the gas stands in a straight line:

$$ \frac{1}{\Phi} = \frac{1}{\Phi_0}\,\bigl(1 + K\,[\ce{He}]\bigr). $$ {#eq:ktn-gas-line}

Here $\Phi_0$ is the yield without gas, and $K$ says how well the gas calms. It is the line that you know from the partner that puts out a glow (@sec:glw-partner). Here it is a *reaction* that is put out.

The law is simpler than the molecule. Above 300 nm the measured points bend a little, and with 325 nm they bend much. The people who measured them take this as a sign that acetone can break from two excited states [@blitz2006]. A problem of this chapter looks into it (@exr:ktn-lines-that-bend).

::: example ex:ktn-gas-calms (How much gas halves it?)
*The question.* For light of 302 nm the measured points give $K = 142 \pm 10$ L/mol [@link2025]. How much helium halves the yield at 295 K?

*Work.* The yield is half when $K[\ce{He}] = 1$. So $[\ce{He}] = 1/142 = 0.00704$ mol/L, or 7.0 mmol/L. As a pressure this is $p = [\ce{He}]\,RT = 0.00704 \times 0.08314 \times 295 = 0.17$ bar.

*Check.* The air around you has about 40 mmol/L of molecules. A sixth of this is no thick gas.

*And with weaker tickets?* In the points for 325 nm the yield at about 0.01 bar is already half of the yield at the first measured point. A molecule with little left over waits long, and one that waits long gets hit.
:::

So a yield for a molecule in a gas needs one more word: *in how much of which gas?* High in the air the gas is thin, and acetone breaks more easily there. That is why people measured all this.

::: check chk:ktn-enough
1. In @fig:ktn-check-enough, which of the four photons can break the bond of its molecule? In which case is it impossible even for a warm molecule?
2. "The yield at 327.5 nm is small because the photon has too little energy." What is wrong, and what is right in this sentence?
3. A bond opens at a rate of $2 \times 10^{8}$ in a second, and all other ways together have $6 \times 10^{8}$. What is the yield? What is it when a gas adds another $8 \times 10^{8}$?
4. Someone finds a yield of 0.9 for a photon that brings 30 kJ/mol *less* than the bond costs. Name two things that you would check.
:::

::: figure fig:ktn-check-enough {fig=p9-10-check-has-it-enough width=1}
For question 1. Four invented molecules with their weakest bonds, and four photons. RT is 2.5 kJ/mol.
:::
