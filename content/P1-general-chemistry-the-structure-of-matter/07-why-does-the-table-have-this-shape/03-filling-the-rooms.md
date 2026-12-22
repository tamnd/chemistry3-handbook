---
title: Filling the rooms
---

You have read the electrons of eighteen elements from their spectra. Now turn the task around. Somebody gives you only the number of electrons, say 34. Can you say where they sit without any instrument?

Think of a house with rooms, where each room has two beds. The guests come one by one, and each takes the cheapest free bed. The rooms are the orbitals. Two electrons fit into one, with opposite spins, as Chapter 6 found. An atom in which no electron could go lower is in its *ground state*. All that is missing is the list of prices: which room comes after which?

## The list of rooms {#sec:per-the-list}

You have most of the list already. The ridges of the last section began in the order 1s, 2s, 2p, 3s, 3p. @fig:per-rooms-and-floors goes on from there.

::: figure fig:per-rooms-and-floors {fig=p1-07-rooms-and-floors width=0.9}
The rooms in the order in which they fill, for the first 36 elements. The heights show the order and are not to scale.
:::

One step is a surprise. After 3p you expect 3d, for it has the same number 3. But potassium, element 19, begins 4s. How do we know? From its price. The new electron of potassium is held by only 4.34 eV, and it sits in 4s. The lines of its light also tell where 3d lies: an electron in 3d has 2.67 eV more [@kramida2024]. So in a potassium atom 3d lies higher than 4s, and it is empty. This answers the question at the start of the chapter. You take the electron from *4s*. The trap was 3d: there is no electron in it that you could take.

::: model mod:per-filling (The rule of n plus l) {lean="none: an order found in measured spectra, and not a theorem"}
The electrons fill the subshells in the order of growing $n + \ell$. Of two subshells with the same sum, the one with the smaller $n$ comes first. Here $n$ is the number in the name, and $\ell$ is 0 for s, 1 for p, 2 for d and 3 for f.
:::

Test it. 3d has $3 + 2 = 5$ and 4s has $4 + 0 = 4$, so 4s comes first. 4p has $4 + 1 = 5$, the same as 3d, and 3d has the smaller $n$. So the order is 4s, 3d, 4p. The whole list is easy to draw: write the subshells in rows and columns and follow the slanted lines in @fig:per-diagonal.

::: figure fig:per-diagonal {fig=p1-07-diagonal-is-a-memory-aid width=0.8}
Follow each arrow down to the left, and then take the next one. The number at the arrow is $n + \ell$.
:::

Be careful with the word "rule". There is no short proof of it from the laws for electrons. It was found in spectra, and it is a good memory aid. It fits the ground state of most atoms, and @fig:per-diagonal holds nothing more than that. There is a reason behind the first half of it, and @sec:pul-penetration has it: an s electron comes close to the nucleus now and then and is held better than its number says.

::: misconception mis:per-shelves (The orbitals are shelves with fixed heights)
*"4s lies below 3d. The rule says so."* It does in potassium, as @sec:per-the-list shows. It does not in all atoms. Take one electron and put it outside the same 18 others, but change the nucleus. @fig:per-four-s-and-three-d has five cases, all measured. With 19 or 20 protons 4s is lower. From 21 protons on 3d is lower, and soon it is far lower. The levels belong to one atom with its own nucleus and its own electrons. There is no list of heights that holds for all.
:::

::: figure fig:per-four-s-and-three-d {fig=p1-07-four-s-and-three-d width=1}
One electron outside the 18 electrons of argon, for five nuclei. The energies come from the lines in the light of these atoms and ions [@kramida2024]. The level of 4s is drawn at the same height in each column.
:::

Keep this figure in mind. It comes back in @sec:what-the-rule-does-not-give, where iron loses electrons and does it in an order that looks wrong.

## Writing it down

Write the name of each subshell and put the number of its electrons on top. This is the **electron configuration** of an atom. For sodium it is

$$ \ce{Na}\colon\ 1\mathrm{s}^2\,2\mathrm{s}^2\,2\mathrm{p}^6\,3\mathrm{s}^1. $$

You have seen it before. It is the spectrum of sodium, from the deepest peak to the last one, with the areas as small numbers. A configuration is a short way to write a photoelectron spectrum, and not a code that somebody made up.

The first ten electrons sit as in neon. So we write $[\ce{Ne}]$ for them, and sodium becomes $[\ce{Ne}]\,3\mathrm{s}^1$. The sign in brackets stands for the inner electrons, the *core*. What comes after it is what other atoms meet. Look back at the third view in @fig:per-three-views-sodium: now you can read it.

::: example ex:per-selenium (Thirty-four guests)
Where do the 34 electrons of selenium sit? Go along the list and take away what each subshell holds: 1s takes 2, 2s takes 2, 2p takes 6, 3s takes 2 and 3p takes 6. These are the 18 electrons of argon. Of the 16 that are left, 4s takes 2 and 3d takes 10. The last $16 - 2 - 10 = 4$ go into 4p. So selenium is
$$ [\ce{Ar}]\,3\mathrm{d}^{10}\,4\mathrm{s}^2\,4\mathrm{p}^4. $$
The measured configuration is the same. For writing we put 3d before 4s, so that equal numbers $n$ stand together. Other books write in the order of filling. Both mean the same atom.
:::

The walk along the list is the same for each atom, so you can hand it to a computer. Here is the rule in the language Go:

```go file=examples/P1/fill-the-levels/main.go region=fill
// fill puts the electrons into the subshells by the rule of n + l.
func fill(electrons int) (list []string) {
    for sum := 1; ; sum++ {
        for l := (sum - 1) / 2; l >= 0; l-- { // smaller n first
            e := min(electrons, 2*(2*l+1))
            if e == 0 {
                return list
            }
            list = append(list, fmt.Sprintf("%d%c%d", sum-l, "spdf"[l], e))
            electrons -= e
        }
    }
}
```

The outer loop goes through the sums $n + \ell$. The inner loop goes through the values of $\ell$ that fit, and it begins with the largest one, because this has the smallest $n$. Each subshell takes what is left, but not more than it can hold. The whole program is in the folder `examples/P1/fill-the-levels` of the repository of this book. With the number 34 it prints selenium in the order of filling. Without a number it goes through the elements 1 to 108 and names those that do not follow the rule. How many will there be? @sec:per-where-the-rule-fails has the answer.

## One each, before pairs {#sec:per-one-each}

Carbon has two electrons in 2p, and 2p has three rooms. Do the two share one room, or does each take its own? The configuration $2\mathrm{p}^2$ does not tell. The atom does. @fig:per-one-each-first shows what the lines of carbon's light say.

::: figure fig:per-one-each-first {fig=p1-07-one-each-first width=1}
Left: where the electrons of carbon, nitrogen and oxygen sit. Right: the three states of a carbon atom with two electrons in 2p [@kramida2024]. The boxes of the two upper states are a rough picture, because boxes cannot show all that the theory says about them.
:::

The lowest state has the two electrons in two different rooms, and their spins point the same way. With opposite spins the atom has 1.26 eV more, and there is still another state 2.68 eV up. For comparison, that is about as much as a photon of blue light carries. So the difference is not small.

::: model mod:per-one-each (Hund's rule) {lean="none: a rule found in spectra, and not a theorem"}
When a subshell has more than one orbital, the ground state has as many electrons as possible with parallel spins. Each orbital gets one electron before any gets a second one.
:::

You may find the reason without theory, at least the larger part of it. Electrons push each other. Two in the same room are close together, and two in different rooms are farther apart. That costs less. Why the spins should also be parallel is a harder question. Chapter 6 says that no two electrons with the same spin can be at the same place, so parallel spins also help them to keep out of each other's way.

Now the two small steps back in @fig:per-ridges-against-z have an explanation. In nitrogen each room of 2p has one electron. In oxygen the fourth electron has to go where one is already. It is pushed, and it leaves for 13.6 eV, a little less than in nitrogen. Phosphorus and sulfur repeat this one floor higher.

An electron with no partner in its room is called *unpaired*. Carbon has two, nitrogen has three and oxygen has two again. You can test this with a magnet, because an unpaired electron is itself a tiny magnet and a pair is not. Chapter 12 does it with liquid oxygen.

In the moving form of @fig:per-fill-the-boxes you add the electrons yourself. You can also do it wrong on purpose. Pair the electrons too early, or put the last one a floor too high. These atoms are not impossible. They have too much energy. An electron on a floor that is too high falls down within a tiny part of a second in most cases, and it gives the energy away as light. The lamps and the spectra of Chapter 5 are made of such light. Electrons that are paired too early can wait much longer. An oxygen atom with two full rooms in 2p and an empty one keeps its extra energy for about two minutes, if no other atom hits it [@kramida2024]. So the rules of this section do not say what an atom may do. They say where it ends up when you leave it in peace.

::: figure fig:per-fill-the-boxes {fig=p1-07-fill-the-boxes width=1 interactive=fill-the-boxes}
Carbon, oxygen and iron in boxes, in the order of filling. In the moving figure you add the electrons and choose how, and it tells you when a rule is broken.
:::

::: check chk:filling-the-rooms
1. Write the configuration of silicon, element 14, first in full and then with a noble gas in brackets.
2. Which subshell fills after 5s? Use $n + \ell$.
3. How many unpaired electrons has silicon?
4. Find the mistake: "Vanadium has 23 electrons, so it is $[\ce{Ar}]\,3\mathrm{d}^5$."
5. An atom has the configuration $1\mathrm{s}^2\,2\mathrm{s}^2\,2\mathrm{p}^5\,3\mathrm{s}^1$. Which element is it, and what will happen to it soon?
:::
