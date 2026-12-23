---
title: The pull that is left
---

Take a sodium atom and look for its loosest electron. Chapter 7 gives the address: one electron sits in 3s, and the ten others are deeper, in 1s, 2s and 2p. What does it cost to pull the one in 3s out?

You can work out two answers before anyone measures. For an atom with a single electron, Chapter 5 has a formula. A nucleus with $Z$ protons holds one electron in the level $n$ with the energy
$$ E = \qty{13.6}{eV} \times \frac{Z^2}{n^2}. $$ {#eq:pul-one-electron}

The first answer forgets the ten other electrons. Then 11 protons pull on an electron with $n = 3$, and the price is $13.6 \times 121/9 = 183$ eV. The second answer hides behind them. Ten electrons near the nucleus might cancel ten protons, so that the outer electron sees a charge of 1. That gives $13.6 \times 1/9 = 1.5$ eV.

The measured price is 5.14 eV [@kramida2024]. It lies between the two, and much closer to the second. So the ten electrons do hide the nucleus, and they do it well but not perfectly. @fig:pul-pull-minus-shield shows the account for this electron. There is a large pull and a large push, and the atom is held together by the small rest.

::: figure fig:pul-pull-minus-shield {fig=p1-08-pull-minus-shield width=1}
The outer electron of sodium. Eleven protons pull it in, and ten electrons push it out. The arrows are to scale, and the rest, 1.8, is the one that fits the measured price. The clouds are not to scale.
:::

## How can electrons hide a nucleus? {#sec:pul-how-to-hide}

Electrons do not block the pull as a wall blocks the wind. The pull of the protons goes through everything. The inner electrons add a push of their own, and the push takes away a part of the pull.

How large a part depends on where the pushing electron is. Think of its cloud as a ball of thin shells, one inside the other, like an onion. For the law of force of Chapter 4 there are two rules, and Newton already had them for gravity:

- A shell that lies closer to the nucleus than you pushes as if all its charge sat in the centre. It cancels its full share of the pull.
- A shell that lies farther out than you does nothing at all. Its near side is close and pushes you one way, and its far side is larger and pushes you the other way. The two are exactly equal.

The second rule is the strange one. Stand inside the shell of @fig:pul-onion-shells, twice as far from one side as from the other, and look both ways through the same narrow cone. On the far side the cone cuts out a piece that is twice as wide and twice as high. It has four times the charge. But at twice the distance each bit of charge pushes only a quarter as much. The two pieces cancel, and so does every other pair.

::: figure fig:pul-onion-shells {fig=p1-08-onion-shells width=1}
Two shells of negative charge, cut open. Outside, the electron is pushed away as if from the centre. Inside, the near piece and the far piece push equally, one against the other.
:::

So an electron hides one proton from you only while it is nearer to the nucleus than you are. An electron far below you hides almost one full proton. An electron in your own shell is nearer about as often as it is farther, so it hides much less. An electron above you hides nothing.

This weakening of the pull by the other electrons is called **shielding**. We write $\sigma$ for the number of protons that are hidden. What is left for the electron is the **effective nuclear charge** $Z_\mathrm{eff}$.

::: model mod:pul-effective-charge (One electron and what is left of the pull) {lean="none: a rough model of an atom, not a theorem"}
Each electron of an atom behaves nearly as if it had a nucleus to itself, with the charge
$$ Z_\mathrm{eff} = Z - \sigma. $$ {#eq:pul-zeff}
The energy to pull it out is then about
$$ E_\mathrm{i} \approx \qty{13.6}{eV} \times \frac{Z_\mathrm{eff}^2}{n^2}. $$ {#eq:pul-price}
The numbers $Z$ and $\sigma$ count protons and have no unit.
:::

The word "nearly" is honest. The electrons move, and each move changes the push on all the others. The model replaces this crowd by one steady average. You will see how far you can trust it.

## The pull is not a cake {#sec:pul-not-a-cake}

Many learners have another picture. A nucleus has so much pull, and the electrons divide it among themselves. When one electron leaves, the others get larger pieces.

::: misconception mis:pul-shared-pull (The electrons share the pull)
*"In $\ce{Na+}$ the pull of 11 protons is shared among 10 electrons, so each gets more of it than in Na."* In a study with 979 students in Singapore, aged 16 to 19, half of them agreed with a sentence like this one [@taber2007].

Let helium decide. It has 2 protons and 2 electrons. If the electrons shared the pull, each would get one proton, like the electron of hydrogen, and the first electron would cost 13.6 eV. If they did not disturb each other at all, each would feel both protons, and the price would be $13.6 \times 2^2 = 54.4$ eV. The measured price is 24.6 eV [@kramida2024].

This is far above the shared value. So each electron feels the whole pull of both protons, and also a push from its partner. @fig:pul-sharing-is-wrong shows the three cases, and @sec:pul-how-to-hide has the reason for the push.
:::

::: figure fig:pul-sharing-is-wrong {fig=p1-08-sharing-is-wrong width=1}
Three guesses for helium. Blue arrows are the pull of the nucleus, and brown arrows are the push of the other electron. Only the picture in the middle fits the measured price. The arrows of the push are longer than they should be, so that you can see them.
:::

The wrong picture has a true part. After sodium has lost one electron, the ten others *are* held more tightly. An electron in 2p costs 38.0 eV in the atom and 47.3 eV in $\ce{Na+}$ [@kramida2024]. But no piece of pull was handed round. Deep inside the atom the force on it hardly changes, since the electron in 3s was outside and did next to nothing there. The difference lies on the way out. In the atom the leaving electron passes the one in 3s, and from there on this one hides a proton too. In $\ce{Na+}$ nobody is there to hide it. The pull stays stronger for the rest of the way, so the whole trip costs more. @fig:pul-way-out follows the electron from the nucleus outward.

::: figure fig:pul-way-out {fig=p1-08-way-out width=1 interactive=way-out}
The charge that pulls on a 2p electron of sodium on its way out: the 11 protons less all the electrons that are nearer to the nucleus. In the shaded part the atom pulls less than the ion. Computed with the clouds of Slater's rules.
:::

## First road: from the price {#sec:pul-first-road}

How large is $Z_\mathrm{eff}$? You can turn @eq:pul-price round and compute it from a measured price:
$$ Z_\mathrm{eff} \approx n\sqrt{\frac{E_\mathrm{i}}{\qty{13.6}{eV}}}. $$ {#eq:pul-road}

::: example ex:pul-sodium-potassium (Sodium against potassium)
The prices are 5.139 eV for the 3s electron of sodium and 4.341 eV for the 4s electron of potassium. With 13.606 eV for hydrogen,
$$ \begin{aligned} \text{Na:}\quad Z_\mathrm{eff} &= 3 \times \sqrt{\frac{\qty{5.139}{}}{\qty{13.606}{}}} = \qty{1.84}{}, \\ \text{K:}\quad Z_\mathrm{eff} &= 4 \times \sqrt{\frac{\qty{4.341}{}}{\qty{13.606}{}}} = \qty{2.26}{}. \end{aligned} $$

So more of the pull is left in potassium, as you might expect from the larger nucleus. But look how little it is. Eight protons came in, and eight electrons came with them. Of the eight new protons, 7.6 are hidden and 0.4 are left over.

Against this gain stands a loss. The electron is now in the level $n = 4$, farther out, and @eq:pul-price divides by $n^2$. The square of the charge grows from 3.40 to 5.10, which is a factor of 1.50. The square of $n$ grows from 9 to 16, a factor of 1.78. The distance wins.
:::

You can do the same with a ruler in @fig:pul-price-to-charge. Go across from the price to the curve of the right level, and then down to the charge. The two curves also show what the level does. At the same charge an electron with $n = 4$ is always the cheaper one.

::: figure fig:pul-price-to-charge {fig=p1-08-price-to-charge width=0.85}
The price of an electron as two curves, one for each level. The dashed lines lead from the measured prices of sodium and potassium to the charges that are left.
:::

This is the answer to the question from the start. The nucleus of potassium is stronger, and nearly all of the extra strength is hidden. The electron is farther away, and that costs more than the rest of the extra pull brings.

## Why s lies deeper than p {#sec:pul-penetration}

In a hydrogen atom 2s and 2p have the same energy. In a lithium atom they do not. Its outer electron sits in 2s and costs 5.39 eV. Light can lift it to 2p, and from there it costs 3.54 eV [@kramida2024]. In hydrogen both would cost 3.40 eV. Nothing about lithium's nucleus depends on the name of the orbital. So where does the difference come from?

Remember the two rules for shells. What counts is how often the electron is *inside* the others. @fig:pul-penetration compares the two clouds. Most of the 2s cloud is farther out than the 2p cloud. But 2s has a small second hill close to the nucleus, inside the inner shell. An electron in 2s is found there in 3.4 percent of all cases, and one in 2p in only 0.3 percent. While it is there, it feels nearly the whole nucleus.

::: figure fig:pul-penetration {fig=p1-08-penetration width=1}
The chance to find an electron at the distance $r$ from the nucleus, in 2s and in 2p. The shaded part is the inner shell of lithium, up to the ball that holds 90 percent of it. Computed from the clouds of a hydrogen atom.
:::

A few percent sounds like little. But so close to the nucleus the pull is enormous, and the rare visits pay for the whole difference. We say that the 2s electron [penetrates]{.idx} the inner shell.

Sodium shows the same effect in three steps. Lift its outer electron to 3p, and it costs 3.04 eV from there. Lift it to 3d, and it costs 1.52 eV. A single electron with $n = 3$ around one proton would cost 1.51 eV. So an electron in 3d sees ten protons hidden by ten electrons, nearly perfectly. It almost never gets inside. Here your second guess from the start of this section comes true. @fig:pul-sodium-lifted has the three levels.

::: figure fig:pul-sodium-lifted {fig=p1-08-sodium-lifted width=1}
The outer electron of sodium in three orbitals with $n = 3$ [@kramida2024]. The heights are to scale. The blue line is the energy that all three would have around a single proton.
:::

You have seen one of these steps with your own eyes. When the electron falls back from 3p to 3s, the atom gives off light with 2.10 eV. This is the yellow of a salty flame, one of the lines of Chapter 5.

## Second road: from a rule {#sec:pul-second-road}

The first road needs a measured price. Can you estimate $Z_\mathrm{eff}$ with nothing but the periodic table? In 1930 John Slater wrote down a short set of rules for this. They were made to fit atoms, and they are not derived from a law. For an electron in an s or p orbital with the number $n$, add up what the others hide [@newton2023]:

| The other electron is in | It hides |
| --- | --- |
| the same shell, s or p | 0.35 of a proton |
| the shell $n - 1$ | 0.85 |
| a deeper shell | 1.00 |

Between the two electrons in 1s the number is 0.30. You see the two rules for shells in this table: the deeper the other electron, the more it hides. (For an electron in 4s, Slater also puts 3.7 in the place of $n = 4$. We leave this out.)

::: example ex:pul-slater (Four atoms by the rules)
*Sodium*, 2 and 8 and 1. The outer electron has nobody in its own shell:
$$ \sigma = 8 \times \qty{0.85}{} + 2 \times \qty{1.00}{} = \qty{8.80}{}, \qquad Z_\mathrm{eff} = 11 - \qty{8.80}{} = \qty{2.20}{}. $$

*Magnesium*, 2 and 8 and 2. One more proton pulls, and one more electron stands in the same shell:
$$ \sigma = 1 \times \qty{0.35}{} + \qty{8.80}{} = \qty{9.15}{}, \qquad Z_\mathrm{eff} = 12 - \qty{9.15}{} = \qty{2.85}{}. $$

*Chlorine*, 2 and 8 and 7. The staircase of @fig:pul-slater-steps shows the sum:
$$ \sigma = 6 \times \qty{0.35}{} + \qty{8.80}{} = \qty{10.90}{}, \qquad Z_\mathrm{eff} = 17 - \qty{10.90}{} = \qty{6.10}{}. $$

*Potassium*, 2 and 8 and 8 and 1:
$$ \sigma = 8 \times \qty{0.85}{} + 10 \times \qty{1.00}{} = \qty{16.80}{}, \qquad Z_\mathrm{eff} = 19 - \qty{16.80}{} = \qty{2.20}{}. $$
:::

::: figure fig:pul-slater-steps {fig=p1-08-slater-steps width=1}
What is left for an outer electron of chlorine. The bars are to scale. The largest part is taken away by the eight electrons one shell deeper, and the six in the same shell take only 2.10.
:::

Read the results as a story. From one element to the next in a row, a proton pulls with 1 and the new electron hides only 0.35. So 0.65 is left over at each step, and the pull on the outer shell gets stronger and stronger. Then the row is full, and the next electron begins a new shell. All the others are now below it, and the pull drops back to 2.20. Try it in @fig:pul-shield-slider, step by step from neon to sodium.

::: figure fig:pul-shield-slider {fig=p1-08-shield-slider width=1 interactive=shield-slider}
Sodium and magnesium by the rules of Slater. The numbers in the discs count the electrons in each shell. Below, there is one box for each proton: brown boxes are hidden from the outer electron, and green ones are left. The pale strip in magnesium is the 0.35 that the second electron of the same shell hides. The discs are not to scale.
:::

The table of Slater is short enough for a few lines of code. Here they are in the language Go:

```go file=examples/P1/slater/main.go region=charge
// charge gives the protons that an outer electron still feels.
func charge(protons int, shells []int) float64 {
    hidden := 0.0
    outer := len(shells) - 1
    for n, e := range shells {
        switch {
        case n == outer && n == 0:
            hidden += 0.30 * float64(e-1) // the two in 1s
        case n == outer:
            hidden += 0.35 * float64(e-1) // no electron hides itself
        case n == outer-1:
            hidden += 0.85 * float64(e)
        default:
            hidden += 1.00 * float64(e)
        }
    }
    return float64(protons) - hidden
}
```

The whole program is in the folder `examples/P1/slater` of the repository of this book. Use it for a question that takes some time by hand. From manganese to iron one proton is added, and the new electron goes into 3d, not into the outer shell. The shells of manganese have 2, 8, 13 and 2 electrons, and those of iron 2, 8, 14 and 2. The rules give 3.60 and 3.75. The step is 0.15 and not 0.65, because an electron one shell deeper hides 0.85 of the new proton. So the outer electrons of these two metals are held almost equally.

## Two roads, two numbers {#sec:pul-two-roads}

Now compare. For sodium the first road gave 1.84 and the second 2.20. For chlorine the price of 12.97 eV gives 2.93, and the rules give 6.10. That is no small difference. @fig:pul-two-roads-zeff has all elements up to calcium. At the start of each row the two roads agree fairly well, and at its end they are far apart. Is one of them wrong?

::: figure fig:pul-two-roads-zeff {fig=p1-08-two-roads-zeff width=1}
The effective charge of the outer electron in two ways: from the measured price of the first electron, and from the rules of Slater. Both climb along a row and fall at the start of the next. Only the first one shows the two small steps down.
:::

They answer different questions. The rules tell how strongly the nucleus pulls on an electron *while it lives in the atom*. The price tells what you pay when it *leaves*. And when it leaves, the others do not sit still.

Follow the money in chlorine, with @fig:pul-relaxation-bill. Held by a charge of 6.10, an outer electron would cost $13.6 \times 6.10^2/9 = 56$ eV. But the six others in its shell lose a neighbour that pushed them. For each of them $Z_\mathrm{eff}$ grows by 0.35, to 6.45. So each sinks deeper by $13.6 \times (6.45^2 - 6.10^2)/9 = 6.6$ eV, and the atom gets this energy back. The bill is
$$ 56 - 6 \times \qty{6.6}{} = 16\ \text{eV}. $$
The measured value is 13 eV. A set of rules with three numbers in it comes within a quarter of the truth, and it explains why the two roads part. In sodium nobody else is in the outer shell, so nobody sinks, and the roads stay together.

::: figure fig:pul-relaxation-bill {fig=p1-08-relaxation-bill width=1}
The bill for the first electron of chlorine. Six neighbours sink deeper when it leaves, and each gives back 6.6 eV.
:::

Keep both, and say which one you mean. For the size of an atom, the next section asks how strongly the cloud is pulled in, and there the rules are the better guide. For the energy of the first electron use the price itself. Books print other lists of $Z_\mathrm{eff}$ too, from larger computations. A number for $Z_\mathrm{eff}$ without its method tells you little.

::: check chk:the-pull-that-is-left
1. Your friend says: "The inner electrons block the pull, so the outer electron does not feel the protons." What is wrong in this sentence?
2. The first electron of lithium costs 5.392 eV. Compute $Z_\mathrm{eff}$ from this price.
3. Find $Z_\mathrm{eff}$ for an outer electron of oxygen with the rules of Slater.
4. From fluorine to neon and from neon to sodium one proton is added. Why does the pull that is left grow in the first step and fall in the second?
5. Which electron of an atom with $n = 4$ would you expect to lie deepest, one in 4s, 4p or 4d? Give the reason in one sentence.
:::
