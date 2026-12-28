---
title: One Number for Each Pattern
---

## The number belongs to the pattern {#sec:hld-belongs-to-the-pattern}

Take two ions with the charges +1 and −1 at the distance $r_0$. They pull each other with some energy. Now put the same two ions into a crystal. How many times larger is the energy for one pair? This factor is the Madelung constant $M_\mathrm{A}$ (@def:cyc-madelung-constant), and the pull of the whole crystal is

$$ E_\mathrm{pull} = -M_\mathrm{A}\,\frac{C\,\lvert z_+z_-\rvert}{r_0}, \qquad C = \qty{138935}{kJ.pm/mol}. $$ {#eq:hld-pull}

Look at what the constant does *not* contain. The charges stand beside it, and the distance stands beside it. Blow the crystal up to twice its size: every distance doubles, and the ratios between them stay. So the constant stays too. It knows the pattern of plus and minus, and nothing else.

::: figure fig:hld-constants {fig=m2-06-constants-side-by-side width=1}
The constant for six patterns, against the number of nearest neighbours of the other sign. All were computed again for this book from ideal patterns.
:::

What does the figure tell? From one neighbour to two and to four, the constant grows fast. Then it bends. Six neighbours give 1.7476, and eight give 1.7627, which is less than one percent more. More neighbours of the other sign bring more neighbours of the own sign with them, a little farther out.

There is a second surprise at four neighbours. A flat layer of salt has nearly the same constant as zinc blende, which fills all three directions. An ion does not ask for much beyond its nearest surroundings. The next section makes a method out of this.

## Eight should win {#sec:hld-eight-should-win}

Now a question that sounds easy. The CsCl type has the larger constant. Should not every salt with one plus and one minus choose it?

Put numbers in. At the distance of salt, 282.0 pm, the NaCl type has a pull of −861.0 kJ/mol. The CsCl type has −868.4 kJ/mol *at the same distance*. The gain is 7.4 kJ/mol.

But is the distance the same? In the CsCl type eight neighbours crowd around each ion, and not six. Eight push harder than six, so the crystal is a little wider. How much wider may it be before the gain is gone? The pull goes with $M_\mathrm{A}/r_0$, so the answer is the ratio of the two constants, $1.76267/1.74756 = 1.0086$. If the distance grows by 0.9 percent, the whole advantage is eaten up.

::: figure fig:hld-same-distance {fig=m2-06-same-distance-other-type width=1 interactive=same-distance-other-type}
The pull in the NaCl type and in the CsCl type. The two curves nearly touch. With a distance that is 4 % longer, the CsCl type is the loser. Move the distances and find the place where both are equal.
:::

In a simple model, where each neighbour pushes with the same power law, the distance grows by about 4 percent (@exr:hld-when-eight-wins). Then the CsCl type loses more than 20 kJ/mol. So the NaCl type should always win.

And yet caesium chloride exists. In @sec:cyc-caesium-trap you saw that the sizes of the ions do not explain it well either. Something is missing in our balance. Remember this gap. It will be closed in @sec:hld-clouds, by a part of the energy that we have not named yet.

> **What the pull can decide.** Between two types with different charges, or with distances that differ by many percent, the pull decides. Between two types that differ by one percent, it cannot. Then the small parts of the energy have the vote.

::: check chk:one-number-for-each-pattern
@fig:hld-check-which-gains shows two types with the same two ions. In type B the distance is 2 % longer.

1. Which one has the larger pull? Do it with two divisions.
2. What more do you need before you may say which type the salt takes?
:::

::: figure fig:hld-check-which-gains {fig=m2-06-check-which-gains width=1}
Two types for one salt. The rings are flat drawings, in the crystal the neighbours stand around the ion on all sides.
:::
