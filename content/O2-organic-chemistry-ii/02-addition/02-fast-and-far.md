---
title: Fast and Far
---

Ethanal in water needs time. At 25 °C and pH 7 the glass is half of the way to its balance after roughly half a minute [@doussin2013]. In ice water the same takes about three minutes. Now a little acid goes into the glass, or a little base. The balance is reached many times faster. And when it is reached, you count the molecules again and find 55 % of hydrate, exactly as before. How can something push so hard on the speed and not at all on the end?

To see it you have to follow the electrons. There are two routes, and each one has its own helper.

## The route with a base {#sec:add-base-route}

Water is a partner with patience. It has a lone pair, but it holds this pair well. A hydroxide ion has a pair too, and it has a negative charge. It gives its pair more easily. So this route begins with a better partner. Before you look at @fig:add-base-route, ask for the next move: what does the pair of the hydroxide ion do, and where does the second line of C=O go?

::: figure fig:add-base-route {fig=o2-02-base-route width=1}
The route with a base. A hydroxide ion comes in and another one goes out. The proton that changes its place is grey.
:::

First comes move A. The hydroxide ion gives a pair to the carbon atom, and the second line of C=O goes to oxygen. This oxygen atom now has a negative charge. Then it takes a proton from a water molecule that is near. Look at what is left over: a hydroxide ion. It is not the ion that came in, for that one is bound to carbon now. But one went in and one came out, and nobody can tell them apart.

## The route with an acid {#sec:add-acid-route}

The second route does not make the partner better. It makes C=O poorer. An oxonium ion puts a proton on the oxygen atom of C=O, and now the group has a whole positive charge. A weak partner is enough for such a group. Water can come in as it is.

::: figure fig:add-acid-route {fig=o2-02-acid-route width=1}
The route with an acid. A proton goes on, water comes in, and a proton goes off. In each frame the whole charge is +1.
:::

There are three steps in @fig:add-acid-route, and only the one in the middle has a letter. It is move A again. The first step and the last step move a proton between oxygen atoms. This is proton traffic: fast, both ways, and without a letter in our count. At the end one oxonium ion is there again, and so the acid is not used up.

Now compare the two routes. The base helps the one that gives the pair, and the acid helps the one that takes it. And there is a rule that saves many wrong drawings. Hydroxide and oxonium ions do not live side by side in large amounts, because they make water. So in the route with an acid, no $\ce{HO-}$ and no carbon with $\ce{O-}$ stands in any frame. In the route with a base, no $\ce{H3O+}$ and no oxygen atom with three bonds stands in any frame.

::: figure fig:add-catalyst-back {fig=o2-02-catalyst-comes-back width=1}
Both routes as wheels. The helper goes in at the top and comes out again after each turn.
:::

A substance that makes a reaction faster and comes back unchanged is a *catalyst*, as you know from P2, Chapter 7. @fig:add-catalyst-back shows why a small amount is enough. One hydroxide ion can serve one molecule after the other. How large is its effect? One mole of oxonium ions in a litre makes the reaction 1,000 to 10,000 times faster than it is with the water only. One mole of hydroxide ions in a litre does 100 to 1,000 times more than that [@doussin2013]. In water at pH 7 both are so thin that they do not help much. This is why the reaction is slowest near the middle of the pH scale (@exr:add-bottom-of-the-curve).

## Why the end does not move {#sec:add-end-stays}

A catalyst opens a new way over the hill. The new way is open in both directions. If it lets more molecules in, it also lets more molecules out, and this must be true to the last digit.

::: derivation der:add-catalyst-twice {lean="none: a short argument about two rates, with a law of nature in its middle"}
**The same factor two times.** Without a catalyst, an aldehyde takes up water with the constant $k_1$, and a hydrate loses it with the constant $k_{-1}$. In the balance both rates are equal, so $K_\mathrm{h} = k_1/k_{-1}$. A catalyst adds a second way with the constants $k_2$ and $k_{-2}$.

Suppose that $k_2/k_{-2}$ were larger than $K_\mathrm{h}$. Then in the balance more molecules would go in over the new way than come out over it, and the extra ones would come out over the old way. The molecules would run in a circle for ever, and one could drive a machine with it. No such machine exists. So $k_2 = K_\mathrm{h}\,k_{-2}$. Now put both ways together:
$$ \frac{k_1 + k_2}{k_{-1} + k_{-2}} = \frac{K_\mathrm{h}\,k_{-1} + K_\mathrm{h}\,k_{-2}}{k_{-1} + k_{-2}} = K_\mathrm{h}. $$ {#eq:add-same-factor}
Both rates grow by the same factor $1 + k_{-2}/k_{-1}$, and the constant stays.
:::

Is there a measurement that supports this? For methanal in water at 22 °C, two speeds were measured, each one in its own study. The constant for the way in is 9.7 1/s, and the one for the way out is 0.0066 1/s [@winkelman2002; @doussin2013]. Divide them and you get about 1,470. Most other groups did not look at speeds. They counted the molecules that still had C=O at the balance. One such study gave 2,270 at 20 °C [@doussin2013]. So two different ways lead to a constant of the same size, but not to the same digits. The constants for methanal in older papers differ by more than a factor of three, because it is hard to count so few free molecules [@winkelman2002].

::: figure fig:add-lower-pass {fig=o2-02-lower-pass-same-valleys width=1}
The hill of ethanal with a catalyst and without it. The pass comes down and the two valleys stay. The heights of the passes are drawn by eye, and the valleys are 0.5 kJ/mol apart.
:::

In the drawing of the energy it takes one look. @fig:add-lower-pass has two passes and one pair of valleys. The speed depends on the pass, and the shares depend on the valleys. A catalyst works at the pass only.

::: misconception mis:add-catalyst-moves-the-end
"With more acid you get more hydrate." In interviews and tests, many students think that a catalyst moves the end of a reaction. P2, Chapter 7, has the studies, and they are about simpler reactions. We found none about C=O. The thought comes from a true observation: with acid there is more product *after one second*. Ask the question a second time for the next morning. Then both glasses have the same shares, for the reason in @sec:add-end-stays.
:::

## A hydrate that nobody sees {#sec:add-heavy-oxygen}

For acetone the share of hydrate is 0.20 %. Can one be sure that acetone takes up water at all? One can, with a mark. There is a heavy kind of oxygen, $\ce{^{18}O}$. It does the same chemistry, but a mass spectrometer can tell it from the common kind. Acetone with common oxygen goes into water with heavy oxygen. What do you expect after some time?

::: figure fig:add-oxygen-places {fig=o2-02-oxygen-changes-places width=1}
Heavy oxygen in water moves into acetone. The hydrate in the middle has two OH groups with the same standing, and either of them can leave.
:::

In the hydrate the heavy oxygen atom of the water and the old oxygen atom sit on the same carbon atom. When the hydrate loses water, it can lose either of them. In half of the cases the heavy one stays, and acetone goes away with a new oxygen atom. Without a hydrate there is no way to make this exchange so easily.

Two chemists measured it in 2025, near pH 7 and at 25 °C. The exchange has a constant of $2.0 \times 10^{-4}$ 1/s [@bhattacharjee2025]. That is a half-life of 58 minutes. So in one afternoon nearly every acetone molecule in the glass has been a hydrate, though at each moment only one of 500 is. We read the abstract of this work and not the full paper.

## An ion attacks: 1903 {#sec:add-lapworth}

Who found out that the partner comes first and the proton later? The question was asked long before anybody could draw it with arrows. In 1903 Arthur Lapworth in London studied how hydrogen cyanide adds to a C=O group [@lapworth1903]. This substance is one of the strongest poisons that chemists know. We tell his story because of its logic, and it is no work for a school or a home.

Lapworth chose a compound with C=O that is bright yellow, and its product has almost no colour. So the colour was his clock. He thought of two pictures. In the first, the whole molecule H-CN adds. In the second, a cyanide *ion* comes first and a proton follows. What does each picture say about a little base, and about a strong acid?

::: figure fig:add-lapworth {fig=o2-02-what-1903-saw width=1}
Two pictures of one reaction and what each of them foretells. The last column is what Lapworth saw.
:::

If the whole molecule adds, a base should do nothing useful, because it takes molecules of H-CN away. If the ion adds, a base should help, since it makes ions, and a strong acid should hold the reaction back. The yellow colour faded faster with a trace of base, and it stayed when a strong acid was there. The speed followed the amount of the ions. So an ion with a pair attacks, and this is the move A of @fig:add-base-route.

There is a trap in this story. Here a strong acid slows an addition, and in @sec:add-acid-route it makes an addition faster. Both are true. Water has its lone pair with or without acid, so for water the acid only helps C=O. The cyanide ion loses its free pair when it takes a proton. Before you say what an acid does, ask what it does to *each* of the two partners.

::: check chk:add-routes
1. @fig:add-check-route has four frames. Which belongs to the route with an acid, and which to the route with a base? One of them cannot stand in either route. Which one, and why?
2. In the route with a base, a hydroxide ion comes in. Is it the same ion that goes out at the end?
3. A glass of ethanal is in balance. You add a little acid. What happens to the share of hydrate, and what happens to the number of molecules that change in each second?
4. The balance of 2,2-dimethylpropanal lies at 19 % of hydrate. A catalyst makes the way in 50 times faster. By how much does the way out change?
5. In which of the two routes is C=O made poorer, and in which one is the partner made richer?
:::

::: figure fig:add-check-route {fig=o2-02-check-which-route width=1}
Four frames for the check questions. The word in the corner is missing.
:::
