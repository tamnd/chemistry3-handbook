---
title: One electron hides the other
---

The first step used the clouds of electrons that do not see each other. But they do see each other. Stand where one electron stands and look toward the nucleus. You see two protons, and you see a part of the other electron in front of them. On average the pull is a little weaker than that of two protons. In such a pull a cloud would not be so narrow. So let us give the cloud a size that can change, and find the best one.

## Three costs and one knob {#sec:hli-knob}

Take the same function for both electrons, and leave its size open:
$$ \Phi = \mathrm{e}^{-\zeta r_1}\,\mathrm{e}^{-\zeta r_2} = \mathrm{e}^{-\zeta(r_1 + r_2)} . $$ {#eq:hli-one-size}

This is a family of guesses with one number to turn, as in Chapter 7. What does the atom pay for a certain $\zeta$? There are three bills.

- *Motion.* A cloud that is twice as narrow bends four times as much. Each electron has $\tfrac12\zeta^2$, and two have $\zeta^2$.
- *Pull.* A cloud that is twice as narrow is twice as near to the nucleus. Each electron has $-Z\zeta$, and two have $-2Z\zeta$. For helium the $Z$ in this term is 2, and *it stays 2*. The nucleus has not lost a proton.
- *Push.* From @eq:hli-five-eighths it is $\tfrac58\zeta$.

Together:
$$ E(\zeta) = \zeta^2 - 2Z\zeta + \tfrac58\zeta . $$ {#eq:hli-three-bills}

Turn the knob in @fig:hli-turn-the-charge. Make the cloud a little wider than with $\zeta = 2$. The pull gets weaker, and that costs energy. The motion gets cheaper, and the push gets cheaper, too. For a while the two savings are larger than the loss. Then they are not.

::: figure fig:hli-turn-the-charge {fig=q1-08-turn-the-charge width=0.97 interactive=turn-the-charge}
The three costs of helium against the size of the cloud, and their sum. The lowest point of the sum lies left of $\zeta = 2$. On the web page you turn the size and read the three bills. Computed.
:::

::: law law:hli-best-charge (The best size of the cloud) {evidence=lab:hli-one-family lean="none: the lowest point of a parabola"}
For a nucleus with the charge $Z$ and two electrons in the same function $\mathrm{e}^{-\zeta r}$ the energy is lowest for
$$ \zeta = Z - \tfrac5{16}, \qquad E = -\left(Z - \tfrac5{16}\right)^2 \text{ hartree.} $$ {#eq:hli-best}
:::

The proof is one line. The slope of @eq:hli-three-bills is $2\zeta - 2Z + \tfrac58$, and it is zero at $\zeta = Z - \tfrac5{16}$. Put this back into the three bills. They add up to $\zeta^2 - 2\zeta \cdot \zeta = -\zeta^2$.

::: example ex:hli-second-step (The second step)
*For helium* $\zeta = 2 - 0.3125 = 1.6875$, and
$$ E = -\qty{1.6875}{}^2 = -\qty{2.8477}{}\ E_\mathrm{h} = -\qty{77.49}{eV}. $$
Of the 4.17 eV that were missing, 2.66 are found, and 1.52 eV are left. The first electron now costs $77.49 - 54.42 = 23.07$ eV, and the table says 24.59 eV.

*Who paid?*

| In hartree | Motion | Pull | Push | Sum |
| --- | ---: | ---: | ---: | ---: |
| $\zeta = 2$ | 4.000 | −8.000 | 1.250 | −2.750 |
| $\zeta = 1.6875$ | 2.848 | −6.750 | 1.055 | −2.848 |
| Change | −1.152 | +1.250 | −0.195 | −0.098 |

Look at the last row. Three large changes nearly cancel, and a tenth of a hartree is left over. The push itself saved the least. The cloud got wider because the push had shifted the balance between motion and pull.
:::

The hill of the cloud moves from 26.5 to 31.4 pm (@fig:hli-two-clouds-compared). The atom has grown by a fifth.

::: figure fig:hli-two-clouds-compared {fig=q1-08-two-clouds-compared width=0.9}
The chance of finding an electron at the distance $r$, for the two clouds. The nucleus is the same, and it has two protons in both cases. Computed.
:::

## What 1.69 is not {#sec:hli-not-the-nucleus}

Many books say: "The electron feels a charge of 1.69 and not of 2." Be careful with this sentence. Go back to the three bills. If 0.31 of a proton were gone, we would have had to write 1.69 in the *pull*. We wrote 2 there. The number 1.6875 is the size of a cloud, and nothing else (@fig:hli-one-electron-hides-the-other).

::: figure fig:hli-one-electron-hides-the-other {fig=q1-08-one-electron-hides-the-other width=0.95}
Left, a cloud with $\zeta = 2$. Right, the best cloud, with $\zeta = 1.69$. The nucleus has the same two protons in both drawings. What changed is the cloud.
:::

Here is a test that catches the error. Suppose that each electron moved around a charge of 1.6875 and that there were no push. Then the energy would be $2 \times (-\tfrac12 \times 1.6875^2) = -2.848$ hartree. This is the same number! Is the picture right after all? Look at its bills: motion 2.848 and pull $-5.695$. In the atom the pull is $-6.750$ and the push is $+1.055$. The sum agrees, and no part of the pull does. So the picture is a way to remember a number. It is not what happens.

And there is a second number with a similar name. In P1 the effective charge came from the *price* of an electron (@eq:pul-road). For helium the price is 24.587 eV, and $\sqrt{24.587/13.606} = 1.344$. So one book says 1.69 and another one says 1.34. Both are right.

| Question | Answer for helium |
| --- | ---: |
| Which charge has a one-electron cloud of this *size*? | 1.69 |
| Which charge has a one-electron atom with this *price*? | 1.34 |

Why are they so far apart? The push belongs to the *pair*. When you look for the best size, each electron counts half of it, and the number $\zeta$ goes down by $\tfrac5{16}$, so the cloud gets wider. When one electron leaves, it takes the whole push $\tfrac58\zeta$ with it. Keep the other electron as it is, with $\zeta = 1.6875$, and add up what leaves: pull 3.375, motion 1.424 and push 1.055 hartree. The price is $3.375 - 1.424 - 1.055 = 0.896$ hartree, or 24.4 eV, and this gives 1.34 already. Then the electron that stays shrinks its cloud from 1.69 to 2. That gives back 1.3 eV and moves the number only a little, to 1.30. (The table has 1.34, because the price in the table is higher than ours by the 1.52 eV that are still missing.) A number for "the charge that an electron feels" belongs to a question. Ask for the question first.

::: check chk:hli-charge
1. @fig:hli-check-charge has three clouds for one atom. One is the best one. Which cloud is too narrow, and which of the three bills is too high for it?
2. What are the best $\zeta$ and the energy of Li⁺?
3. In the best cloud of helium, how large is the pull if you wrongly put 1.6875 for the nucleus? How large is it in truth?
4. The push between the electrons gets switched off slowly. What does the best $\zeta$ do?
:::

::: figure fig:hli-check-charge {fig=q1-08-check-charge width=0.9}
For the first question. The chance of finding an electron at the distance $r$ for three clouds around the same nucleus.
:::
