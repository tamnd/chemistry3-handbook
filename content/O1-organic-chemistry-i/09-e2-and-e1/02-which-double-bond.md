---
title: Which Double Bond?
---

Here is the answer to the question on the opening page. 2-Bromo-2-methylbutane has two inner hydrogen atoms and six outer ones. By chance, one quarter of the alkene would come from the inner ones. In London the measured part was 71 % [@dhar1948tertiary], as @fig:eli-chance shows. The two inner hydrogen atoms give more than twice as much alkene as the six outer ones.

Did you write "less"? That was a good thought. The outer hydrogen atoms are more, and they are easier to reach. So something must work against the count, and it must be strong.

::: figure fig:eli-chance {fig=o1-09-chance-against-measured width=1 interactive=alkene-counter}
Two alkenes from 2-bromo-2-methylbutane at 25 °C. The first bar is chance: 2 hydrogen atoms of 8. The second bar is measured with ethoxide (E2). The third one is measured without a base, and it belongs to Section 9.4.
:::

## A fair comparison {#sec:eli-fair}

@fig:eli-chance compares 71 with 25. But how much more often does one inner hydrogen atom leave than one outer one? That is a better question, because it lets you compare molecules with different numbers of hydrogen atoms.

::: derivation der:eli-preference-per-hydrogen {lean="none: a short calculation with two ratios"}
**The preference for each hydrogen.** Let $n_\mathrm{in}$ be the number of inner hydrogen atoms and $x_\mathrm{in}$ the part of the alkene that they give. For the outer ones write $n_\mathrm{out}$ and $x_\mathrm{out}$. Each inner hydrogen atom gives the part $x_\mathrm{in}/n_\mathrm{in}$, and each outer one gives $x_\mathrm{out}/n_\mathrm{out}$. The preference $q$ is one part divided by the other:

$$ q = \frac{x_\mathrm{in}/n_\mathrm{in}}{x_\mathrm{out}/n_\mathrm{out}} = \frac{x_\mathrm{in}}{x_\mathrm{out}}\cdot\frac{n_\mathrm{out}}{n_\mathrm{in}}. $$ {#eq:eli-preference}

If only chance decides, then the parts go with the numbers of hydrogen atoms, and $q = 1$.
:::

::: example ex:eli-per-hydrogen
**Seven to one.** *With ethoxide, 2-bromo-2-methylbutane gives 71.1 % 2-methylbut-2-ene from 2 inner hydrogen atoms and 28.9 % 2-methylbut-1-ene from 6 outer ones. How large is the preference? How large is the difference of the two hills for each hydrogen atom?*

*Solution.* By @eq:eli-preference

$$ q = \frac{\qty{71.1}{}}{\qty{28.9}{}}\cdot\frac{6}{2} = \qty{2.46}{} \times 3 = \qty{7.4}{}. $$

One inner hydrogen atom leaves 7.4 times as often as one outer one. At 25 °C this factor belongs to a difference of $2.48 \times \ln 7.4 = \qty{5.0}{kJ/mol}$ between the hills.

*Check.* Put $q = 1$ into the formula. Then the inner part is $2/8 = 25$ %, the number from chance. With $q = 7.4$ it is $2 \times 7.4/(2 \times 7.4 + 6) = 71$ %, as measured.
:::

## Why the inner one? {#sec:eli-why-inner}

What is better about the inner way? Compare the two alkenes. 2-Methylbut-2-ene has three carbon groups on its double bond, and 2-methylbut-1-ene has two. More groups on the double bond make an alkene more stable. You can see this by its heat. When hydrogen joins an alkene, heat comes out, and an alkene that is lower from the start gives less. @fig:eli-branches-lower has the numbers for four small alkenes. Chapter 10 tells how they are measured, and why the groups help.

::: figure fig:eli-branches-lower {fig=o1-09-more-branches-lower width=1}
Four alkenes with the formula $\ce{C4H8}$, and the heat that comes out when each one takes up hydrogen [@linstrom2026]. The more groups the double bond has, the less heat is left to give.
:::

But an alkene lies behind the pass, and the choice falls on the pass. So why should the lower alkene help? Look at the two ways in @fig:eli-two-hills. In the E2 step the double bond is already half made on the pass. What helps the whole double bond helps the half one too, in part. This is the thought of @mod:hil-hammond, and the numbers fit it. The two alkenes differ by 6.4 kJ/mol, and the two hills by 5.0 kJ/mol for each hydrogen atom.

::: figure fig:eli-two-hills {fig=o1-09-two-alkenes-two-hills width=1}
Two ways from one valley, counted for one hydrogen atom each. The lower alkene has the lower pass, and most of its advantage is there already on the pass.
:::

## A rule with a name {#sec:eli-rule}

In 1875 Alexander Zaitsev in Kazan put many such results into one sentence. His countryman Alexander Popov had said something like it three years before, but the rule has the name of Zaitsev [@wikipediazaitsev2026].

::: definition def:eli-regioselectivity {lean="none: a definition, with nothing to prove"}
**Regioselectivity.** A reaction has **regioselectivity** when it can happen at two or more places of one molecule and prefers one of them.
:::

::: model mod:eli-zaitsev (Zaitsev) {lean="none: a model from experiments"}
The **Zaitsev rule** says: when an elimination can give two alkenes, the main one has more carbon groups on the double bond. It holds for a base that is not large, and for a molecule in which the hydrogen atoms at both places can reach the right shape.
:::

How good is the rule? The next table has two more bromides with ethoxide at 25 °C [@dhar1948secondary].

| Bromide | Inner hydrogens of all | Inner part by chance, % | Inner part measured, % | Preference $q$ |
|:-------------|:-------------|:-------------|:-------------|:-------------|
| 2-bromo-2-methylbutane | 2 of 8 | 25 | 71 | 7.4 |
| 2-bromobutane | 2 of 5 | 40 | 81 | 6.5 |
| 2-bromopentane | 2 of 5 | 40 | 71 | 3.7 |

The inner way leads each time. But it never has 100 %, and the preference is not one fixed number. The authors say that such a part can be wrong by up to 3 %. So the rule tells you the main product. It does not tell you the only product.

## When the rule turns round {#sec:eli-large-base}

The rule speaks of a base that is not large. What does a large one do? The *tert*-butoxide ion carries three methyl groups close to its oxygen atom. It must bring the oxygen atom to a hydrogen atom, and between the branches of the bromide there is little room. The outer hydrogen atoms stand free, as @fig:eli-large-base shows.

::: figure fig:eli-large-base {fig=o1-09-a-large-base width=1}
2-Bromo-2,3-dimethylbutane with a small and with a large base, each atom as large as the room that it takes. The hydrogen atom that the base takes is green. The small ion reaches the inner one. The large one comes to an outer one more easily.
:::

With *tert*-butoxide this bromide gives four times as much of the outer alkene as of the inner one [@reusch2023e2]. So the main product is the other one, and the rule fails.

But be fair to the small numbers. This molecule has six outer hydrogen atoms at the two methyl groups beside the bromine, and one inner one. By chance the ratio would be 6 to 1, and it is 4 to 1. So $q = 6/4 = 1.5$. For one hydrogen atom the inner place is still a little better. The large base has taken away almost all of the advantage, and then the count decides.

## A bond that cannot form {#sec:eli-bridge}

There is a second limit, and it is harder. In the bromide of @fig:eli-bridge two rings share three atoms, and the bromine stands at the head of the bridge. Its neighbours have hydrogen atoms. A strong base should give an alkene. Yet such small bridges do not form a double bond at the head.

::: figure fig:eli-bridge {fig=o1-09-not-on-the-bridge width=1}
1-Bromobicyclo[2.2.1]heptane, a cage of seven carbon atoms. A double bond at the head would need three groups in one plane. The cage holds them in the shape of a tent.
:::

Look at the carbon atom at the head. In an alkene each of the two carbon atoms has its three neighbours in one plane with it. The cage does not allow this. It pulls the three bonds back to one side. So the double bond would be bent out of shape, and the pass is much too high. Julius Bredt wrote this down in 1902 and again in 1924 for small bridges [@wikipediabredt2026].

For a hundred years his rule stood in the books as a wall. In 2024 a group in California made such alkenes after all, for a moment only, and caught them at once with a partner [@mcdermott2024]. The rule still tells you what to expect: you will not find such an alkene as a product in a flask.

::: misconception mis:eli-rule-is-law
"By the Zaitsev rule the product is 2-methylbut-2-ene, so the other alkene does not form." A rule that names the main product is easily read as a law that forbids the rest. But in the first line of the table 29 of 100 alkene molecules went the other way. A large base makes the "wrong" alkene the main one, and a cage forbids the "right" one. Say the part and the conditions, and not only the name of the rule (@sec:eli-rule).
:::

::: check chk:eli-main-alkene
1. @fig:eli-check-main has four bromides with a small, strong base. Which alkene is the main one in each case?
2. In which of the four does the rule have nothing to choose?
3. A bromide gives 60 % of the inner alkene from 2 inner hydrogen atoms and 40 % of the outer one from 3 outer ones. How large is the preference for each inner hydrogen atom?
4. A friend says: "71 % is less than three quarters, so the inner way has nearly no advantage." What has the friend not counted?
:::

::: figure fig:eli-check-main {fig=o1-09-check-main-alkene width=1}
Four bromides for the check questions.
:::
