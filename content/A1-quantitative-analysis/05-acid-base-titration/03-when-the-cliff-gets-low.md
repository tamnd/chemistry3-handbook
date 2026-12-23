---
title: When the Cliff Gets Low
---

Boric acid, $\ce{H3BO3}$, is a weak acid, and it is easy to dissolve. A flask holds 25.00 mL of it with 0.100 mol/L, phenolphthalein is in, and the base runs. At 2 mL the liquid turns faintly pink. At 5 mL it is a little pinker. At 20 mL it is as pink as it will get, and nothing ever jumped. The person at the burette did nothing wrong. This titration cannot work, and you could have known it before the flask was filled.

## Two things make a cliff low {#sec:abt-two-things}

@fig:abt-five-strengths has five acids with the same concentration, and @fig:abt-three-dilutions has one strong acid at three concentrations. Compare the heights of the steep parts.

::: figure fig:abt-five-strengths {fig=a1-05-five-strengths width=1}
Five acids of 0.100 mol/L with base of 0.100 mol/L: a strong one and four weak ones. The part after 25 mL is the same for all. The part before it climbs with the constant of the acid. Computed with @eq:abt-volume.
:::

After the end, all five curves run together, because then only the extra base counts. Before the end, each acid holds the pH near its own $\mathrm{p}K_\mathrm{a}$. A weak acid has a high $\mathrm{p}K_\mathrm{a}$, so it begins high, and little room is left for a jump. The cliff is squeezed from below.

::: figure fig:abt-three-dilutions {fig=a1-05-three-dilutions width=1}
One strong acid at 0.1, 0.01 and 0.001 mol/L, each with base of the same concentration. The cliff loses height at both ends.
:::

When everything gets thinner, the cliff is squeezed from both sides. The acid before the end makes the water less acidic than it did, and the extra base after the end makes it less basic. In the middle stands pH 7, and it does not move.

How high is a cliff? We need an agreement on where it begins and ends. A good titration should be right to one part in a thousand. So let us look at the pH when 99.9 percent of the base is in, and again at 100.1 percent. The change between these two is what the eye or the instrument gets to see.

::: example ex:abt-strong-and-thin (The same acid, a hundred times thinner)
A strong acid, 25.00 mL, with base of the same concentration. What is the pH 0.1 mL before the equivalence point, and 0.1 mL after it?

*With 0.1 mol/L:* before it, 0.010 mmol of $\ce{H3O+}$ are left in 49.9 mL. This is $2.0 \times 10^{-4}$ mol/L, so the pH is 3.70. After it, 0.010 mmol of $\ce{OH-}$ are too much in 50.1 mL, and the pH is 10.30. The jump is 6.6 units.

*With 0.001 mol/L:* everything is a hundred times less. The pH goes from 5.70 to 8.30, which is 2.6 units.

Each factor of ten in the concentration takes one unit from the bottom and one from the top. At $10^{-4}$ mol/L the same two volumes give 6.62 and 7.38, and no dye can see the end.
:::

## A number for the height {#sec:abt-height}

For a weak acid you can write the height in one line. Take $f$ for the small part of the base that is missing, or too much. Here $f = 0.001$.

::: derivation der:abt-height (The height of the cliff) {lean="none: an estimate with the short rules, checked in the text against the exact curve"}
*Before the end*, the part $f$ of the acid is still there and the rest is ion. The ratio of ion to acid is nearly $1/f$, so
$$ \mathrm{pH}_1 = \mathrm{p}K_\mathrm{a} + \log_{10}\frac{1}{f} = \mathrm{p}K_\mathrm{a} + 3 . $$
*After the end*, let $c'$ be the concentration that the analyte would have in the full flask. Then the extra hydroxide has the concentration $f c'$, and
$$ \mathrm{pH}_2 = 14 + \log_{10}(fc') = 14 + \log_{10}c' - 3 . $$
Take the difference and write 14 as $-\log_{10}K_\mathrm{w}$:
$$ \mathrm{pH}_2 - \mathrm{pH}_1 = \log_{10}\frac{K_\mathrm{a}c'}{K_\mathrm{w}} - 6 . $$ {#eq:abt-height}
:::

For ethanoic acid in our flask $c' = 0.050$ mol/L, because the volume has doubled. So $K_\mathrm{a}c' = 8.7 \times 10^{-7}$, the logarithm is 7.94, and the cliff is 1.9 units high. The exact curve gives 1.95.

The equation has only one quantity in it: the product $K_\mathrm{a}c'$, compared with $K_\mathrm{w}$. An acid that is ten times weaker costs one unit. A solution that is ten times thinner costs one unit as well. And here you see who the opponent is. The base has to take the last protons away from the analyte, while the water has protons to give, too. If the acid holds its proton nearly as tightly as water does, then the base cannot tell the two apart.

| $\mathrm{p}K_\mathrm{a}$ | Exact height within ± 0.1 % | @eq:abt-height | What an eye sees |
| --- | --- | --- | --- |
| 3 | 3.69 | 3.70 | a sharp change |
| 5 | 1.72 | 1.70 | a good change with the right dye |
| 7 | 0.30 | −0.30 | a slow change |
| 9 | 0.03 | −2.30 | nothing |
| 11 | 0.00 | −4.30 | nothing |

For the weakest acids the estimate is negative, and the exact height is not. The short rules have left the curve. But the message stays: when @eq:abt-height gives a small number or a negative one, there is no cliff.

Slide the two quantities yourself in @fig:abt-cliff-builder.

::: figure fig:abt-cliff-builder {fig=a1-05-cliff-builder interactive=cliff-builder width=1}
The cliff for an acid of your choice. In print you see three pairs of strength and concentration. In the web edition you choose both, and the height within ± 0.1 % is written beside the curve.
:::

## Will it work? {#sec:abt-will-it-work}

How much height is enough? That depends on who looks. A pH meter that is read carefully can use a jump of 0.2 or 0.3. An eye with a dye needs more, because the colour of a dye takes nearly two units to go over from one side to the other (@sec:buf-which-dye). Many books use a simple border: $K_\mathrm{a}c'$ should be at least $10^{-8}$. What does this buy? The exact curve gives 0.42 units within ± 0.1 percent for this product, whether you reach it with a weak acid in much or with a stronger one in little. So the border is a border for a meter, or for a person who is content with ± 0.3 percent. @fig:abt-will-it-work has the whole map.

::: figure fig:abt-will-it-work {fig=a1-05-will-it-work width=1}
Constant and concentration on one map, with the height of the cliff within ± 0.1 % as lines. The upper left corner works with a dye. Between the lines for 2 and for 0.4 you need a meter. The line for 2 is no wall: vinegar lies almost on it, and a dye still does. In the grey part no titration in water will do.
:::

Now look for boric acid on the map of @fig:abt-will-it-work. Its $\mathrm{p}K_\mathrm{a}$ is 9.24 [@harveyacpka2026], so $K_\mathrm{a}c' = 2.9 \times 10^{-11}$. It lies far in the grey part. Within ± 0.1 percent the pH moves by 0.02. A person who reads the pH to 0.2 units, which is good for an eye, would be wrong by about 2 percent of the volume. Ammonium salts, which are in many fertilizers, have the same trouble, with $\mathrm{p}K_\mathrm{a} = 9.25$.

And still laboratories titrate boric acid and ammonium every day. How? Nobody can move the cliff, so they change the crowd. There are three tricks, and Harvey describes them all [@harveyac92].

*Make the acid stronger.* Mannitol, a sugar alcohol from sweets, binds to the borate ion. This pulls protons off the boric acid, and it now behaves like an acid with $K_\mathrm{a} = 1.5 \times 10^{-4}$. The cliff of the mixture is 2.9 units high.

*Turn the question round.* The ammonium ion is a hopeless acid, but its partner, ammonia, is a fair base. A strong base sets the ammonia free, the vapour is caught in another flask, and there an acid titrates it. The protein in bread and cheese is found in this way, from its nitrogen.

*Leave the water.* The opponent was the water, so take a solvent that gives its protons less easily. Then the scale is longer, and weak acids have room for a jump.

All three belong to a laboratory with its rules, and you only need the idea. Before you call a method impossible, ask which of its two numbers you could change.

## The curve on its head {#sec:abt-mirror}

What about bases? A strong acid runs into ammonia, 25.00 mL with 0.100 mol/L. @fig:abt-mirror shows this curve beside the one of ethanoic acid.

::: figure fig:abt-mirror {fig=a1-05-base-into-acid-acid-into-base width=1}
Ethanoic acid with a strong base, and ammonia with a strong acid. The two constants are nearly equal, so each curve is nearly the mirror image of the other.
:::

The ammonium ion has $\mathrm{p}K_\mathrm{a} = 9.25$, so the constant of ammonia as a base is $14.00 - 9.25 = 4.75$. The one for ethanoic acid is 4.76. If you turn the figure upside down, you can hardly tell which is which. The equivalence point of ammonia lies at pH 5.28, on the acidic side, for the same reason as before: the flask is then full of ammonium ions, and they are an acid.

Everything that you learned about the height holds for bases with $K_\mathrm{b}$ in the place of $K_\mathrm{a}$. And one thing never works: a weak acid with a weak base. Then the cliff is squeezed from below and from above. This is why the titrant is a strong acid or a strong base in every method of this chapter.

::: check chk:abt-will-it-work
@fig:abt-check-will has three points on the map, A, B and C. They are vinegar at 0.1 mol/L, an ammonium salt at 0.1 mol/L, and vinegar that was thinned to 0.001 mol/L.

1. Which point is which?
2. For which of the three would you let somebody begin? With a dye or with a meter?
3. An acid has $\mathrm{p}K_\mathrm{a} = 6.0$. The full flask would have $c' = 0.02$ mol/L. Compute the height of the cliff with @eq:abt-height.
:::

::: figure fig:abt-check-will {fig=a1-05-check-will-it-work width=1}
For the check. Three points on the map of @fig:abt-will-it-work.
:::
