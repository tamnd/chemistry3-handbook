---
title: Count the empty places
---

Mendeleev left holes in his table, and three of them were soon filled as he had foretold. But he could not know if there were more. Between two masses there is always room. Between 55.85 and 58.93, between 95.95 and 101.07, how many elements can hide? A scale gives no answer.

A straight line with whole numbers gives one.

## Follow the line {#sec:mos-follow-the-line}

Choose any place on the line, and you know what its X-rays must be, even if nobody has the metal. @fig:mos-stretch-the-line does this for one place.

::: figure fig:mos-stretch-the-line {fig=s13-09-stretch-the-line width=1 interactive=stretch-the-line}
From a place to the line, from the line to a wavelength, and from there to a spot on the plate. The place here is 21, the scandium that Moseley did not have. On the web page you move the place.
:::

For scandium the line gives 0.305 nm. Measured later, it is 0.303 nm [@nistxray2026]. The line knew it before.

Now think of whole numbers. Iron has 26 protons, and cobalt has 27. Can an element stand between them? It would need 26 and a half protons. There is no half proton. So between 26 and 27 there is no room, and nobody has to look for anything there.

That is new. With the mass you could never say: "Here is nothing more to find." With the proton number you can.

## The holes {#sec:mos-the-holes}

In 1914 Moseley went on with nearly thirty other elements, up to gold. For the heavy ones he used another family of X-ray lines, from the second shell. They have their own straight line. @fig:mos-holes-in-the-line has them in their places.

::: figure fig:mos-holes-in-the-line {fig=s13-09-holes-in-the-line width=1}
The line of the heavy elements [@moseley1914]. A dot is an element that Moseley measured. A short stroke is an element that was known, but not measured by him. The three rings are places for which nobody knew an element. The red stroke at 72 is his mistake: he took this place as filled. The text says how it came.
:::

Three rings, at 43, 61 and 75. Moseley named these three, and he wrote that no others are likely to exist between aluminium and gold [@moseley1914, p. 712]. He added that they should not be difficult to find, because everybody could now compute their X-rays.

He was nearly right. There was a fourth hole, at 72. He did not see it, because of thulium. A well known chemist had said that thulium was two elements. Moseley believed him and gave it two places. So the last ones of that row moved up by one, and place 72 looked taken. His line did not fail here. He had no thulium to measure, and he trusted somebody else's count.

::: example ex:mos-foretell-43 (The X-rays of a metal that nobody has)
Molybdenum, 42, has the root 2.039. Ruthenium, 44, has 2.168. What will the strong line of element 43 be?

The steps are equal, so its root is in the middle:
$$ \frac{\qty{2.039}{} + \qty{2.168}{}}{2} = \qty{2.1035}{}. $$
Go back through the two steps of @fig:mos-from-line-to-number. The square of 2.1035 is 4.425, and $0.2998/4.425 = 0.0678$. So look for a line at 0.0678 nm.

Element 43 was made more than twenty years later. A table of today gives 0.0675 nm for it [@nistxray2026].
:::

## How they were filled {#sec:mos-how-they-were-filled}

@fig:mos-when-they-were-found has the four holes and the years.

::: figure fig:mos-when-they-were-found {fig=s13-09-when-they-were-found width=1}
Four empty places, and the year in which the element was reported [@costerhevesy1923; @tacke1925; @perrier1937; @marinsky1947]. Which two took the longest?
:::

Hafnium, 72, and rhenium, 75, came first. Their finders looked in ores, and it was the X-ray lines that told them what they had [@ciaaw2026]. This is Moseley's method at work, ten years after him.

The other two, technetium, 43, and promethium, 61, are not in the ores, or next to nothing of them. None of their isotopes is stable. The longest-lived isotope of technetium has a half-life of about 4 million years [@iaealivechart2026]. That sounds long. But the Earth is about a thousand times older [@usgsage2007], so any technetium from its beginning is gone. People had to make these two. Now you also know why place 43 had no point in @fig:mos-mass-goes-up-but. With no mixture in nature, there is no mean to print.

## A number with a meaning {#sec:mos-a-number-with-a-meaning}

What *is* this number that goes up by one? Moseley wrote: "We have here a proof that there is in the atom a fundamental quantity, which increases by regular steps as we pass from one element to the next. This quantity can only be the charge on the central positive nucleus" [@moseley1913, p. 1031]. @fig:mos-number-is-a-charge puts the two side by side.

::: figure fig:mos-number-is-a-charge {fig=s13-09-number-is-a-charge width=1}
The number of the place and the plus charges in the nucleus, for three neighbours. The nuclei are drawn much too large, and their neutrons are left out.
:::

He was not the first to think so. A Dutchman, Antonius van den Broek, had proposed it, and Moseley says so on the same page. But it was a guess, and Moseley gave it a measurement.

Be exact about what he did. He did not look into a nucleus and count protons. The word *proton* did not exist yet. He measured wavelengths, and he found a whole number that goes up by one. Rutherford had found a small nucleus with a large plus charge. Put both together, and the number is the charge.

::: misconception mis:mos-only-a-place (The proton number is only the number of the place)
It looks like the number of a seat in a cinema: people gave it, and they could give another. It was like that before 1913. But a seat number does not come out of a measurement. The number 29 for copper does, as in @ex:mos-read-the-line. Without the table and without any book, the X-rays of copper still say 29. The place follows from the number, and not the number from the place (@sec:mos-from-a-line-to-a-number).
:::

Now the rule of the table can be said in one line.

::: model mod:mos-order (The order of the table) {lean="none: a rule for a table, not a statement to prove"}
The elements stand in the order of their proton number, one for each whole number. The mass has no vote.

This picture is wrong about nothing that we know, but it is not complete: it says what the order is, and it does not say where a new row begins.
:::

Try both orders in @fig:mos-order-by-mass-or-charge.

::: figure fig:mos-order-by-mass-or-charge {fig=s13-09-order-by-mass-or-charge width=1 interactive=order-by-mass-or-charge}
The first sixty places, filled in the order of the mass. Six elements stand in the wrong column. On the web page you change between the two orders, and you see which cells move.
:::

Farther down there is a fourth pair. Thorium has the mass 232.04, and protactinium has 231.04. Thorium stands first all the same, with 90 protons against 91.

::: misconception mis:mos-order-of-mass (The table is in the order of the mass)
It nearly is, and that is why the idea lives so long. Mendeleev himself began with the mass. The order of today is that of the proton number, and at four pairs you can see the difference: argon and potassium, cobalt and nickel, tellurium and iodine, thorium and protactinium. When you want to test which rule a table follows, look at one of them, as in @sec:mos-mass-goes-up-but.
:::

## A short life {#sec:mos-a-short-life}

Who was the man with the third judge? @fig:mos-young-man-1915 has his years.

::: figure fig:mos-young-man-1915 {fig=s13-09-young-man-1915 width=1}
The life of Henry Moseley [@nistmoseley2024; @hsmmoseley]. The part named research is all the time that he had for research.
:::

The staircase was published in December 1913, and the holes in April 1914. In August the war began. Moseley became an officer who looked after telephones and signals. On 10 August 1915 he was killed at Gallipoli, in Turkey. He was 27 years old. His mother wrote in her pocket diary: "My Harry was killed in the Dardanelles" [@hsmmoseley].

He had worked in research for about four years. Each table on the wall of each school has his order.

::: check chk:mos-no-room
1. A newspaper writes: "New element found between copper and zinc." What do you answer?
2. Why could Mendeleev not give this answer?
3. A friend says: "Moseley counted the protons." What did he do in fact?
:::
