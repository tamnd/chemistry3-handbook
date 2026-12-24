---
title: The salt that is not there
---

Suppose that $\ce{NaCl2}$ exists. It would be a white crystal, with one $\ce{Na^2+}$ for every two $\ce{Cl-}$. What would its heat of formation be?

We know most of its ladder. The metal, the chlorine and the electrons do not care which crystal we have in mind. Only one step is missing, and this time it is the last one. If we had a fair guess for the lattice of $\ce{NaCl2}$, we could compute where the crystal lies, above the elements or below them.

## A lattice on loan {#sec:cyc-loan}

Who could lend us a lattice? Look for a crystal with the same charges and nearly the same sizes. The neighbour of sodium does it: $\ce{MgCl2}$ has $\ce{Mg^2+}$ and two $\ce{Cl-}$, and its lattice enthalpy from the table is 2523.6 kJ/mol. An ion $\ce{Na^2+}$ would have eleven protons and nine electrons, $\ce{Mg^2+}$ has twelve and ten. They should not differ by much in size.

This is a guess, and a guess needs an error bar. Take 10 percent, 252 kJ/mol up or down. For real pairs of neighbours the gap is smaller than that or not much larger: $\ce{MgCl2}$ and $\ce{CaCl2}$, one square below, differ by 11 percent.

Before we compute, look at the price of the electrons in @fig:cyc-second-electron-wall. The first electron of sodium is the only one in its outer shell. The second one comes from the shell below, much nearer to the nucleus. It costs nine times as much. For magnesium the second electron is still an outer one. The wall comes at the third.

::: figure fig:cyc-second-electron-wall {fig=i1-02-second-electron-wall width=1}
What each electron costs, in kJ/mol at 25 °C. Between two bars of one element there is sometimes a small step and a wall where the outer shell is empty. For aluminium the wall would come at the fourth electron, which is not drawn. Data: [@wagman1982].
:::

::: example ex:cyc-nacl2 (Sodium with two chlorides)
The table has $\ce{Na^2+}$ at 5176.99 kJ/mol above the elements, and two $\ce{Cl-}$ at $2 \times (-233.13) = -466.26$. So the three ions lie at
$$ \qty{5176.99}{} - \qty{466.26}{} = \qty{4710.7}{kJ/mol}. $$
The borrowed crystal brings us down by 2523.6:
$$ \Delta_\mathrm{f}H(\ce{NaCl2}) = \qty{4710.7}{} - \qty{2523.6}{} = \qty{+2187}{kJ/mol}. $$
The crystal would lie 2187 kJ/mol *above* the metal and the gas. With an error of 252 on the loan it is between 1935 and 2439. The sign is not in doubt.
:::

@fig:cyc-ladder-of-nacl2 shows both ladders on one scale, the one that ends below its start and the one that does not come near it.

::: figure fig:cyc-ladder-of-nacl2 {fig=i1-02-ladder-of-nacl2 width=1}
Left, NaCl. Right, NaCl₂ with the lattice of MgCl₂ on loan. The crystal with two chlorides holds three times as strongly, and that is far from enough. The grey band is the loan with 10 percent more or less.
:::

So much for "more chlorine, more heat". Note what is *not* the reason. The lattice of $\ce{NaCl2}$ would not be weak. It would hold three times as strongly as that of $\ce{NaCl}$. The trouble is the price of the ion. To reach only zero, the crystal would have to hold with 4711 kJ/mol. The strongest crystal of this kind in our table is $\ce{MgF2}$, with 2961.

Look at your prediction from the start of the chapter. Perhaps you had the sign right. Did you have the size? It is five times the heat of $\ce{NaCl}$, with the other sign.

## The salt with too little {#sec:cyc-too-little}

Now to the other side. Magnesium has a cheap first electron too. Why does it never stop at $\ce{MgCl}$? This salt would have $\ce{Mg+}$ and $\ce{Cl-}$, a pattern like rock salt, and we can borrow the lattice of $\ce{NaCl}$.

::: example ex:cyc-mgcl (Magnesium with one chloride)
$\ce{Mg+}$ lies at 891.64 kJ/mol and $\ce{Cl-}$ at −233.13. With the loan of 787.38,
$$ \Delta_\mathrm{f}H(\ce{MgCl}) = \qty{891.64}{} - \qty{233.13}{} - \qty{787.38}{} = \qty{-129}{kJ/mol}. $$
Below zero! Metal and gas would give out heat and become $\ce{MgCl}$. Then why is it in no bottle? Because the elements are not the only thing that it can turn into. Ask for its neighbours:
$$ \ce{2 MgCl(s) -> Mg(s) + MgCl2(s)}. $$
The left side lies at $2 \times (-128.9) = -257.7$, the right side at $-641.3$. So 384 kJ come out, 192 for each mole of $\ce{MgCl}$.
:::

@fig:cyc-mgcl-falls-apart has the picture. $\ce{MgCl}$ stands on a ledge. It is lower than the elements, and the valley beside it is much lower still.

::: figure fig:cyc-mgcl-falls-apart {fig=i1-02-mgcl-falls-apart width=0.9}
Two moles of magnesium, one mole of chlorine gas, and what can become of them. The height of MgCl is computed with a borrowed lattice. That of MgCl₂ is measured.
:::

A reaction in which one substance gives two, one with more and one with less of the same partner, is called disproportionation. You know it from redox chemistry. So every formula has to pass two tests, not one:

- *Is it lower than the elements?*
- *Is it lower than its neighbours, mixed in the right ratio?*

$\ce{NaCl2}$ fails at the first. $\ce{MgCl}$ passes the first and fails at the second. $\ce{NaCl}$ and $\ce{MgCl2}$ pass both.

Nature agrees, and with a fine detail. In a hot gas there are no crystals. There the molecule $\ce{MgCl}$ exists, and the table lists it with −42 kJ/mol. When two such molecules meet a cold wall, the second test begins. In 2007 chemists held magnesium at +1 in a solid that could be kept, and they needed a large organic group on each magnesium atom. The magnesium atoms stand there in pairs, with a bond between them [@green2007].

## The count stops at a wall {#sec:cyc-the-wall}

Do the same for more formulas. @fig:cyc-which-formula-wins has sodium, magnesium and aluminium with one, two and three chlorides. Full points are measured. Open ones are computed with a loan from a neighbour.

::: figure fig:cyc-which-formula-wins {fig=i1-02-which-formula-wins width=1 interactive=test-the-loan}
The heat of formation for one mole of metal, against the number of chlorides. On the right, the lower part is drawn five times as tall. Full points are measured salts, open points are estimates with a borrowed lattice. NaCl₃ would lie far above the frame.
:::

Each curve goes down as long as the electrons come from the outer shell. Each electron more costs energy, but it also raises the charge, and a higher charge makes the crystal hold much more strongly. The crystal wins this race up to the last outer electron. Then the wall comes, the price jumps by thousands, and the curve shoots up.

This is where the simple rule comes from that you learned first: groups 1, 2 and 13 form ions with one, two and three charges. The rule is good. Its reason is not that atoms count to eight.

::: misconception mis:cyc-full-shell (The full shell is the reason)
<!-- chb:allow W006 the wrong idea in the words of the people who hold it -->
*"Magnesium gives two electrons because it wants a full shell, and with a full shell it is stable."* Ask students in college which species are stable. Many choose every one with a full outer shell, even $\ce{Na^7-}$ or $\ce{C^4+}$. They do not look at the charge or at the surroundings [@taber2009].

Test it with the prices of @sec:cyc-who-pays, which @fig:cyc-full-shell-costs shows once more. A magnesium atom by itself lies 2201 kJ/mol *below* the ion $\ce{Mg^2+}$ with its full shell. By itself it would never go there. In a crystal with chloride it does, since the crystal pays 2524. The full shell tells you where the cheap electrons end. What pays for them is the pull between the charges.
:::

::: figure fig:cyc-full-shell-costs {fig=i1-02-full-shell-costs width=0.9}
One mole of magnesium atoms and what it costs to take two electrons. Left, the wrong picture, with the full shell as a low place. Right, the measured heights. The ion comes down only in company.
:::

## What the two tests leave out {#sec:cyc-what-is-left-out}

You have judged salts on paper that nobody can touch. That is a strong tool, so let us say what it cannot see.

*Entropy.* We compared heats. What decides is the Gibbs energy. Half a mole of chlorine gas has a $T\Delta S$ of 33 kJ/mol at 25 °C, and it is lost when the gas goes into a crystal. This moves each result up by some tens of kilojoules. Against 2187 or 192 it is nothing. Against 20 it would matter.

*Speed.* A salt that is not the lowest can still live, if the way down is slow. The two tests judge the end and not the time.

*Other bonds.* We assumed ions. A formula that fails as a salt may exist as a molecule, as $\ce{MgCl}$ does in the hot gas. $\ce{HCl}$ is the best case, and it waits for you in the milestone of this chapter.

*Pressure.* All of this is for the pressure of the air. In 2013 a group computed that from about 200,000 times the pressure of the air on salt should not be the only one. Then they pressed salt together with more sodium or with more chlorine, at more than 500,000 times, and found two of the new solids: $\ce{Na3Cl}$ and $\ce{NaCl3}$ [@zhang2013]. The authors write that such substances go against chemical intuition. At the bottom of our ocean of air, $\ce{NaCl}$ is the only one.

::: figure fig:cyc-check-exists-or-not {fig=i1-02-check-exists-or-not width=0.9}
For the check: four formulas with the enthalpy of their ions and with a lattice on loan. All numbers in kJ/mol.
:::

::: check chk:the-salt-that-is-not-there
1. Compute the four heats of formation in @fig:cyc-check-exists-or-not. Which of the salts fail at the first test?
2. For $\ce{CaCl}$ the second test is $\ce{2 CaCl -> Ca + CaCl2}$. The heat of formation of $\ce{CaCl2}$ is −795.8 kJ/mol. Does $\ce{CaCl}$ pass?
3. A friend says: "$\ce{NaCl2}$ does not exist because its crystal would be too weak." What is wrong?
4. Why can we not say with the same certainty that a salt does not exist if its heat of formation comes out as +15 kJ/mol?
:::

We have borrowed lattices from neighbours, and it worked. But a loan is a poor way to understand something. Why is 787 the number for salt, and why is that of magnesium chloride three times as large? To answer this we must add up a crystal ourselves.
