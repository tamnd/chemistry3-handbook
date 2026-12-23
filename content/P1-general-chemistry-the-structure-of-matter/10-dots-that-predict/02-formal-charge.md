---
title: A charge for each atom
---

Two drawings of carbon dioxide passed all your tests. One is O=C=O. In the other, one oxygen has a triple bond and the other oxygen has a single one. Both have 16 electrons, and in both each atom counts eight. If only one of them is good, the two counts of the last section cannot tell you which.

You need a second way to count. The first one was generous: both partners counted a shared pair as their own. Now divide each shared pair fairly, one electron to each side. Then ask each atom if it has more electrons than it brought.

@fig:lew-formal-charge-count does this with a pair of scissors. A cut goes through the middle of each bond. In O=C=O every oxygen atom keeps its two lone pairs and gets one electron from each of its two bonds. That is six, and six is what it brought. Carbon gets four, and it brought four. The accounts are even.

::: figure fig:lew-formal-charge-count {fig=p1-10-formal-charge-count width=1}
Two drawings of $\ce{CO2}$, cut through the middle of each bond. On the left each atom gets back what it brought. On the right one oxygen is an electron short, and the other has one too many.
:::

In the second drawing they are not. The oxygen with the triple bond gets $2 + 3 = 5$ electrons, one less than it brought. The oxygen with the single bond gets $6 + 1 = 7$, one more. This drawing says that an electron has moved over from one oxygen atom to the other, right across the molecule. But the two ends of the molecule are the same. Why should one of them give an electron to the other? The drawing with even accounts is the better one.

::: definition def:lew-formal-charge (Formal charge) {lean="none: a definition, with nothing to prove"}
The **formal charge** of an atom in a Lewis structure is
$$ q = v - l - b, $$ {#eq:lew-formal-charge}
where $v$ is the number of outer electrons of the free atom, $l$ the number of its lone electrons in the drawing and $b$ the number of its bonds. A double bond counts as two and a triple bond as three.
:::

We write the charge beside the atom when it is not zero. That is the sign at the oxygen of $\ce{OH-}$ in @fig:lew-gallery: $6 - 6 - 1 = -1$.

## Where does the charge of an ion sit? {#sec:lew-ammonium}

Ammonia, $\ce{NH3}$, has a lone pair on nitrogen. A hydrogen ion $\ce{H+}$ comes near. It has no electron at all, and an empty place for two. The lone pair becomes a shared pair, and the ion $\ce{NH4+}$ is made, as @fig:lew-ammonium shows. Lewis used this example too [@lewis1916].

::: figure fig:lew-ammonium {fig=p1-10-ammonium width=1}
Ammonia and a hydrogen ion make the ammonium ion. The curved arrow shows where the pair goes. All eight electrons were there before, on the side of the ammonia. The new bond is of the same kind as the three old ones, and in the ion nobody can tell which was the last.
:::

The plus came with the hydrogen. In the drawing of the ion it stands at the nitrogen. Did it walk? Count: each hydrogen has one bond and no lone electrons, so $1 - 0 - 1 = 0$. Nitrogen has four bonds, so $5 - 0 - 4 = +1$. Before, nitrogen owned both electrons of the lone pair. Now it shares them, and in the fair division it has lost one.

The charges in a drawing always add up to the charge of the whole. This is no accident.

::: derivation der:lew-charge-sum (The formal charges add up)
Add @eq:lew-formal-charge over all atoms. The outer electrons of the free atoms give the sum $B$, the number that the atoms bring. The lone electrons give $L$. Each shared pair is a bond of two atoms, so the bonds give $2b$ if there are $b$ shared pairs in the molecule:
$$ \text{sum of all } q = B - (L + 2b). $$
But $L + 2b$ is the number of electrons in the drawing. So the sum is the number of electrons that the free atoms had, minus the number that are there now. That is the charge of the molecule or ion.
:::

::: lean der:lew-charge-sum
**A computer checked this.** Lean checked that the formal charges add up to the charge of the whole, for every way to draw the dots and lines. So the sum is the same in a good drawing and in a bad one. It finds a lost electron. It does not tell you which drawing is the better one.
:::

So the sum tests your count. For a molecule it must be zero and for $\ce{NH4+}$ it must be $+1$. If it is not, you have lost an electron or found one.

The two counts are quick to write down in the language Go. The number `q` is the fair division, and `count` is the generous one, in which both partners count each shared pair:

```go file=examples/P1/formal-charge/main.go region=charges
// charges gives the formal charge of each atom and the electrons that
// it counts as its own when both partners count a shared pair.
func charges(atoms []string, lone []int, bonds []bond) (q, count []int) {
    for i, a := range atoms {
        q = append(q, outer[a]-lone[i])
        count = append(count, lone[i])
    }
    for _, b := range bonds {
        for _, i := range []int{b.a, b.b} {
            q[i] -= b.lines         // one electron of each pair
            count[i] += 2 * b.lines // both electrons of each pair
        }
    }
    return q, count
}
```

The whole program is in the folder `examples/P1/formal-charge` of the repository of this book. You give it the atoms with their lone electrons, then the bonds. It prints the two numbers of each atom, and it complains when an atom has no full count or when the charges do not add up to the charge of the whole. Forget one lone pair of an ion, and it tells you that two electrons are missing.

## Choosing {#sec:lew-choosing}

Now you can compare drawings. The rules are here in the order of their weight.

1. *Full counts first.* A drawing in which each atom has its full count is better than one in which an atom is short, even if it has more charges.
2. *Small charges.* Zeros are best. A charge of 2 on one atom is a bad sign, and so are two plus signs or two minus signs on neighbours.
3. *The minus goes to the stronger puller.* If there must be a minus, the better drawing has it on the atom with the higher electronegativity.

They are rules of thumb. They come from experience with many molecules and from the fact that it costs energy to move charges apart. No rule in this list is as strict as the count of the electrons. The next example shows how far you can trust them.

::: example ex:lew-thiocyanate (Three drawings of one ion)
The thiocyanate ion $\ce{SCN-}$ has carbon in the middle. Which drawing is the best?

*Count.* $6 + 4 + 5 + 1 = 16$ electrons and $3 \times 8 = 24$ places, so there are four shared pairs. They can lie as $2 + 2$, as $1 + 3$ or as $3 + 1$. @fig:lew-thiocyanate-three has all three.

*Charges with two double bonds.* S: $6 - 4 - 2 = 0$. C: $4 - 0 - 4 = 0$. N: $5 - 4 - 2 = -1$.

*Charges with S-C single.* S: $6 - 6 - 1 = -1$. C: 0. N: $5 - 2 - 3 = 0$.

*Charges with S-C triple.* S: $6 - 2 - 3 = +1$. C: 0. N: $5 - 6 - 1 = -2$.

*Choose.* Each sum is $-1$, as it must be. The third drawing has a charge of 2 and two charges more than needed, so it is out. Between the first two, the third rule decides. Nitrogen has the electronegativity 3.04 and sulfur 2.58, so the minus belongs to nitrogen, and the first drawing wins.
:::

::: figure fig:lew-thiocyanate-three {fig=p1-10-thiocyanate-three width=1 interactive=charge-chooser}
Three drawings of the thiocyanate ion. All have 16 electrons and full counts, and the charges of each add up to $-1$. On the web page you move a pair from one bond to the other in four particles.
:::

Is that so? A crystal can answer, because X-rays measure the distances in it. In one crystal with free $\ce{SCN-}$ ions, the bond from C to S is 162.8 pm long and the bond from C to N is 115.3 pm long [@stephens1970]. @fig:lew-thiocyanate-ruler compares them with bonds about which there is no doubt.

::: figure fig:lew-thiocyanate-ruler {fig=p1-10-thiocyanate-ruler width=1}
Bond lengths in picometres. Open circles: molecules with one good drawing each, measured in the gas [@nistgeometry2022]. Filled: the thiocyanate ion in a crystal [@stephens1970]. The bond to sulfur lies between a single and a double one. The bond to nitrogen is as short as a triple bond.
:::

The winner of our contest foretold two double bonds. The bond to sulfur is a bit longer than that, on the way to a single one. The bond to nitrogen has the length of a triple bond. So the ion has much of the second drawing in it, the one that the third rule put in second place. The rules threw out the bad drawing. They could not decide between the two good ones, and perhaps the question was wrong. Must it be one *or* the other? The next section takes this up.

There is a sequel. When a hydrogen ion joins the nitrogen, the ion turns into the molecule $\ce{HNCS}$. Now the first drawing has no charges at all, and the second has a minus and a plus. In the gas the bond from C to N is 120.7 pm and the one to S is 156.7 pm [@nistgeometry2022]: both moved towards the lengths of double bonds.

## A formal charge is not a real charge {#sec:lew-formal-not-real}

The word "formal" is a warning. The fair division of each pair, one electron to each side, is a way to keep accounts. In Chapter 9 you saw that a real shared pair is seldom shared fairly.

::: example ex:lew-carbon-monoxide (The odd charges of carbon monoxide)
Carbon monoxide is a gas without colour or smell, and it is a poison that kills when it is breathed in [@kinoshita2020]. Here it is only a drawing. Draw CO and compute its formal charges. Compare them with the measured dipole moment of 0.112 D [@nelson1967].

*Count.* $4 + 6 = 10$ electrons and 16 places, so $(16 - 10)/2 = 3$ shared pairs. The four electrons that are left make one lone pair on each atom.

*Charges.* C: $4 - 2 - 3 = -1$. O: $6 - 2 - 3 = +1$. The drawing puts the minus on carbon, although oxygen pulls harder.

*Whole charges.* The two nuclei are 112.8 pm apart [@nistgeometry2022]. One electron charge at 100 pm gives 4.803 D. So whole charges would give
$$ \qty{4.803}{} \times \frac{\qty{112.8}{}}{100} = \qty{5.42}{} \text{ D}. $$

*Compare.* Measured is $0.112/5.42 = 0.021$ of it, about 2 percent. @fig:lew-formal-is-not-real shows the two.
:::

::: figure fig:lew-formal-is-not-real {fig=p1-10-formal-is-not-real width=1}
The Lewis structure of carbon monoxide, and its dipole moment. The bar in white is what the signs in the drawing would give if they were whole charges. The dark one is measured [@nelson1967].
:::

What happened? Three shared pairs pull towards oxygen, because oxygen has the higher electronegativity. The fair division of the triple bond puts a minus on carbon. The two effects work against each other and nearly cancel. A small rest is left, and its direction is a surprise: the negative end is carbon [@awoonorwilliams2016]. So the sign in the drawing was right, and its size was wrong by a factor of fifty.

This is the way to use a formal charge. It is good for comparing drawings of one molecule, and it often marks the atom where something will happen. It does not tell you how much charge you would find there.

::: check chk:formal-charge
1. Compute the formal charges in $\ce{H3O+}$, which has three bonds and one lone pair on oxygen.
2. A drawing of the ion $\ce{CN-}$ has a triple bond and a lone pair on each atom. Which atom has the minus?
3. The formal charges in your drawing of a neutral molecule add up to $-1$. What went wrong?
4. Carbon dioxide could also be drawn with the order C, O, O, as C≡O-O. The C has one lone pair, the O in the middle none and the last O three. All three atoms have full counts. Compute the three charges. Why is O=C=O better?
5. In $\ce{NH4+}$ the formal charge of N is $+1$, and nitrogen has a higher electronegativity than hydrogen. Is the real charge on N larger or smaller than $+1$?
:::
