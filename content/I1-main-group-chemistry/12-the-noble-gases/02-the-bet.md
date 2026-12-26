---
title: The bet
---

Did nobody try in sixty years? Some did, and the best known try came from a good idea. In 1933 Linus Pauling reasoned that a heavy noble gas holds its outer electrons less tightly, because they are far out and many others stand in between. So a compound with fluorine should be possible [@khriachtchev2000]. Don Yost at his institute put xenon and fluorine together. Nothing came of it [@jolly2008].

::: figure fig:nob-sixty-years {fig=i1-12-sixty-years-of-inert width=1}
From the first inert gas to the first compound. The faces are left out on purpose, because we have no pictures of the people that we may print.
:::

Now put yourself into the middle of the 1930s. A foretelling by a great chemist, a test by a skilled one, and no result. What do you believe? Most people believed the test, and @fig:nob-sixty-years shows what followed: nothing, for almost thirty years. But a failed try says only that it did not work *this* way, on *this* day. We have found no page that says for certain why it failed. The question stayed open, and nobody noticed that it was open.

## A salt with oxygen in the wrong place {#sec:nob-wrong-place}

Bartlett did not start with xenon. He worked with fluorides of platinum. One of them, $\ce{PtF6}$, takes electrons from others with great force. That makes it dangerous, and it belongs to a few laboratories in the world. He had a red solid from this work. It turned out to be a salt with the formula $\ce{O2PtF6}$, and its two ions are $\ce{O2+}$ and $\ce{PtF6-}$ [@bartlettlohmann1962].

::: figure fig:nob-red-solid {fig=i1-12-the-red-solid width=1}
What the crystal said. The oxygen molecule has lost an electron, and the platinum fluoride has it. A flat drawing of a pattern in space. The sizes are only roughly right.
:::

Read the salt in @fig:nob-red-solid as a price. To take an electron from an oxygen molecule costs 12.07 eV [@linstrom2026]. That is much, more than from most atoms. The fluoride can pay it.

What else costs about 12 eV? Bartlett looked at a table of such prices, and there it was.

::: figure fig:nob-two-numbers {fig=i1-12-two-numbers-that-match width=1 interactive=place-your-bet}
The price of the first electron, in kJ/mol. The dashed line is the price that the platinum fluoride had already paid. Data: [@kramida2024; @linstrom2026].
:::

::: example ex:nob-bet (From electron volts to a bet)
The first ionization energy is 12.0697 eV for the oxygen molecule and 12.12984 eV for the xenon atom. One electron volt for each particle is 96.4853 kJ for one mole. So
$$ \ce{O2}: \quad \qty{12.0697}{} \times \qty{96.4853}{} = \qty{1164.5}{kJ/mol}, $$
$$ \ce{Xe}: \quad \qty{12.12984}{} \times \qty{96.4853}{} = \qty{1170.4}{kJ/mol}. $$
The gap is 0.060 eV, or 5.8 kJ/mol. That is half a percent of the price.

It is a strange echo. Half a percent too *much* had given the noble gases to the world. Half a percent too *little* to matter took their name away.
:::

::: example ex:nob-other-gases (Would the others do?)
Take the price of oxygen as the mark, and subtract it from each gas in @fig:nob-two-numbers:

| Gas | Price (kJ/mol) | Minus $\ce{O2}$ |
| --- | --: | --: |
| helium | 2372.3 | +1207.8 |
| neon | 2080.7 | +916.1 |
| argon | 1520.6 | +356.0 |
| krypton | 1350.8 | +186.2 |
| xenon | 1170.4 | +5.8 |
| radon | 1037.1 | −127.5 |

The differences were taken before the prices were rounded.

Radon would be an even better bet. But all its isotopes are radioactive, and the longest lived of them is half gone in four days. For argon 356 kJ/mol are missing, more than most single bonds give. Krypton stands between, and a careful person would not bet on it.
:::

## Two ladders {#sec:nob-two-ladders}

A match of two numbers can be an accident. Is there a reason why *these* two numbers should decide? Chapter 2 gave you the tool. Build the two ladders side by side.

::: derivation der:nob-two-ladders (What cancels, and what is left) {lean="none: a sum of steps with one estimate in it"}
Let a gas G, either $\ce{O2}$ or $\ce{Xe}$, go with the platinum fluoride into a crystal of $\ce{G+}$ and $\ce{PtF6-}$. The steps are:

1. G gives its electron: cost $E_1$.
2. The fluoride takes the electron: gain $A$. We do not know $A$. It is the same for both gases.
3. The ions come together: gain $L$, the lattice.

The heat of the whole way is $E_1 - A - L$. Now subtract the way with oxygen from the way with xenon. The unknown $A$ drops out:
$$ \Delta = \bigl(E_1(\ce{Xe}) - E_1(\ce{O2})\bigr) - \bigl(L(\ce{Xe}) - L(\ce{O2})\bigr). $$
The first bracket is 5.8. For the second we need two lattices that nobody had measured. @eq:cyc-kapustinskii needs only the sum of two sizes. Take 420 pm for the oxygen salt. This is an assumption, and we will test it. Then
$$ L(\ce{O2}) = 121380 \times \frac{2}{420}\left(1 - \frac{\qty{34.5}{}}{420}\right) = \qty{530.5}{kJ/mol}. $$
Is $\ce{Xe+}$ larger than $\ce{O2+}$? Say that the distance grows by 5 percent, to 441 pm. The same formula gives 507.4 kJ/mol, so 23 are lost. Together
$$ \Delta \approx \qty{5.8}{} + \qty{23.1}{} \approx \qty{29}{kJ/mol}. $$
:::

So the bet was a little worse than the two numbers say. The way with xenon ends about 29 kJ/mol higher than the way with oxygen, and not 6. Did Bartlett lose then? That depends on one thing: how far does the *oxygen* salt lie below its gases? If it is by more than 29, the xenon salt lies below its gases too. The red solid sat in its vessel and did not fall back into gases. So a good distance was likely, and the bet was good.

This is what makes the argument strong. It does not need the affinity $A$, which nobody knew. It takes an experiment that *worked*, changes one piece, and asks how much the change costs.

## The day, and what it left open {#sec:nob-the-day}

It worked at once. The colourless gas and the red one made a yellow solid [@jolly2008]. Bartlett wrote a short note, and it was printed in June 1962 with the formula $\ce{Xe^+[PtF6]^-}$ [@bartlett1962]. Within the same year others had $\ce{XeF4}$ [@claassen1962] and a fluoride of radon [@fields1962].

::: experiment xp:nob-bartlett (Xenon reacts)
**Claim.** Xenon is not inert. It can lose electrons to other atoms.

**Evidence.** Xenon and a platinum fluoride, two gases, became a solid that has both in it [@bartlett1962]. Before the experiment the reason was there as a number: 1170 against 1165 kJ/mol.

**What it rules out.** The rule that a full shell never takes part in a compound. One case is enough for that.

**What it does not show.** That the solid is $\ce{Xe+}$ and $\ce{PtF6-}$. The argument used these two ions, and the crystal need not have listened.
:::

::: figure fig:nob-not-prove {fig=i1-12-what-it-does-not-prove width=1}
Three sentences about 1962, with what speaks for each. Only the first is beyond doubt.
:::

The last line of the box is no hair-splitting, as @fig:nob-not-prove shows. Nearly forty years later Bartlett himself and three others looked at the solid again. It was not one pure salt. The ion $\ce{XeF+}$ belongs to it, in which xenon *shares* electrons with a fluorine [@graham2000]. So the right bet had been won with a picture that was not right. That is not a shame. A good argument can point to the right door and still be wrong about the room behind it.

::: misconception mis:nob-full-so-dead (A full shell cannot react)
<!-- chb:allow W006 the wrong idea in the words of the people who hold it -->
*"Xenon has a full shell. So it is happy, and nothing can happen to it."* The full shell as the reason for everything is one of the best known ideas of learners [@taber1998]. It was met in school, in college and after it [@coll2003]. For sixty years experts said the same.

@sec:nob-wrong-place has the answer, and @fig:nob-full-so-dead draws it. A full shell says how many electrons there are. It does not say how tightly they are held. In neon the outer electrons are held with 2081 kJ/mol, in xenon with 1170, and both shells are full. The question is never "is it full?" but "what does it cost, and who pays?"
:::

::: figure fig:nob-full-so-dead {fig=i1-12-misconception-full-so-dead width=1}
Wrong and right. On the left all full shells look alike. On the right they have their prices, and an oxygen molecule, whose shell is not full, stands beside xenon.
:::

What must a good bet have? A reason, a number, and a way to lose. "Perhaps something will happen" has none of the three.

::: figure fig:nob-check-krypton {fig=i1-12-check-bet-with-krypton width=0.9}
For the check. How the way with a gas compares with the way of the oxygen salt, for three gases. Computed as in the two ladders, with the same 5 percent for the room of each gas.
:::

::: check chk:the-bet
1. In the salt of @fig:nob-red-solid, which particle lost the electron? How do you see it in the formula with charges?
2. @fig:nob-check-krypton has krypton at about +210. How far below its gases must the oxygen salt lie, so that a krypton salt can exist? Do we know if it does?
3. Why did Bartlett not need the electron affinity of $\ce{PtF6}$?
4. A friend says: "He was lucky, since 1170 and 1165 only happen to be close." What is right in this, and what is wrong?
:::

The fluorides of this section are dangerous. Nothing in this chapter is for your hands, and you will not find out here how any of these fluorides is made. But the numbers belong to everybody. Next we ask what a xenon atom looks like when it has two or four fluorine atoms around it.
