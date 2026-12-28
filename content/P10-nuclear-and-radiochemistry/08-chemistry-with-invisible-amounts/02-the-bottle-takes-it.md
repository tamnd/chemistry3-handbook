---
title: The Bottle Takes It
---

Back to the bottle that lost half of its activity in one night. A chemist would say that the wall has "adsorbed" it, and this is right. But why has nobody ever seen a wall take the salt out of a soup? The glass is the same. So the difference must lie in the numbers.

## Count the seats {#sec:inv-seats}

The surface of glass is no smooth sheet. At its outside many silicon atoms carry an oxygen with a hydrogen, a group that chemists write SiOH. A metal ion can sit down on such a group, or between two of them. People have counted them on silica, the main part of glass: there are 4.9 on each square nanometre when the surface has been in water for long [@marchioro2019]. A square centimetre has $10^{14}$ square nanometres, so it has $4.9 \times 10^{14}$ seats.

This number has a second road. Glass of silica weighs 2.2 g in each cubic centimetre. From this follow $6.6 \times 10^{22}$ atoms in the cube, and so about $1.6 \times 10^{15}$ in the uppermost layer of one square centimetre. One of three atoms at the outside carries a seat. That fits. For a guess on the back of an envelope both roads give the same order:

$$ N_\mathrm{places} \approx a \times 10^{15}\ \mathrm{cm^{-2}}, $$ {#eq:inv-places}

with the area $a$ in square centimetres. When we compute more closely we take the counted value, $4.9 \times 10^{14}$.

::: figure fig:inv-more-seats {fig=p10-08-more-seats-than-guests width=1 interactive=more-seats-than-guests}
Seats and guests. The drawing shows one piece of the wall and the ions in the water beside it. On the left a trace: there are far more seats than guests. On the right a weighable amount: the seats are full, and most of the guests stay in the water. Move the slider and make the amount larger.
:::

::: example ex:inv-polonium-on-glass (Can the wall take all of it?)
*The question.* A bottle has 50 cm² of glass in touch with the water. The water holds 1 MBq of polonium-210, the metal that Marie and Pierre Curie found by its activity. Are there enough seats?

*Guess first.* One megabecquerel sounds like much. Will a tenth of the atoms find a seat? A half?

*Work.* The table of the last section has the atoms, $1.7 \times 10^{13}$. The seats are
$$ 50\ \mathrm{cm^2} \times 4.9 \times 10^{14}\ \mathrm{cm^{-2}} = 2.5 \times 10^{16}. $$
The quotient is $1.7 \times 10^{13} / 2.5 \times 10^{16} = 7 \times 10^{-4}$.

*Look back.* If all of the polonium went to the wall, seven seats of ten thousand would be taken. The wall would not even notice. *A trace can go to the wall as a whole.* This says that it can. Whether it does is a question of binding, and it comes next.
:::

## Why a gram does not notice {#sec:inv-gram}

::: remark rem:inv-recall-seats (Recalled: seats that fill up)
Volume P8 has the law for a surface with a fixed number of places. The odds that a place is taken, taken against free, go up in step with the concentration (@eq:sts-langmuir). At a low concentration nearly all places are free, and the wall takes a fixed *share* of what is in the water. At a high concentration the places are full, and the wall takes a fixed *number*.
:::

A fixed share for a trace and a fixed number for a gram: this is the whole difference. Take a wall with $2.5 \times 10^{16}$ seats that binds an ion so well that half of a trace sits on it. Now let the amount grow.

::: figure fig:inv-gram {fig=p10-08-a-gram-does-not-notice width=1}
Share of the ions that sit on the wall against the number of ions in the bottle. A model with 50 cm² of glass, one kind of seat, and a binding that holds half of a trace. The vertical line marks the number of seats.
:::

On the left of @fig:inv-gram the curve is flat. With a thousand ions or with a million million ions, half of them sit on the wall. Then the number of guests comes near to the number of seats, and the curve falls. At $10^{18}$ ions, less than two millionths of a mole, only two of a hundred have found a seat. For a gram the loss is far below everything that a balance can find.

So a kitchen never sees this, and the laboratory of a chemist who weighs hardly ever. *The wall takes salt from the soup, too. The soup does not notice.* And a trace that is made ten times smaller does not get worse. In the flat part of the curve the share stays the same. What gets worse is that you cannot see the loss with a balance.

::: misconception mis:inv-less-of-the-same (A small amount does the same as a large one, only less of it)
"I know what barium does in a beaker. A trace of barium is the same with fewer atoms, so it does the same."

@fig:inv-error-less shows both. The ions are the same, and each of them meets the same glass. But the seats of the glass can be counted, and the crowd has to be compared with this count. In a gram most ions never find a free seat. In a trace each ion finds thousands. A chemist who has learned barium from a beaker has learned what the *many* do. Go back to @sec:inv-seats and count both sides before you say "the same".
:::

::: figure fig:inv-error-less {fig=p10-08-error-less-of-the-same width=1}
For @mis:inv-less-of-the-same. The same row of seats with a crowd in front of it, and with three guests.
:::

## It has been measured {#sec:inv-measured}

Hospitals test their cameras with hollow balls full of an active solution. The picture must show a ball that is equally bright everywhere. In 2008 a group of such people filled such balls with solutions of three nuclides. The balls were of plastic, a kind of acrylic glass. Iodine-131 filled its ball evenly. Indium-111 and yttrium-90, two metals, made a bright skin at the wall. In the middle of the ball 47 percent of the indium and 46 percent of the yttrium were missing [@park2008].

This is our bottle, and nobody had invented the numbers. Look at the difference between the nuclides, too. Iodine was there as a negative ion and stayed in the water, and the metals went. *Which trace sticks is a matter of chemistry*, not of the rays.

Forty years before, two people in a hospital laboratory had found the same with iron-59 on glass. They warn that the loss can be extreme and can spoil what one computes from the counts [@smith1969]. So plastic is no way out, and glass is none. Each surface has seats for something.

## Dust, filters and tips {#sec:inv-dust}

The bottle is only the largest wall. Take one grain of fine sand dust, a ball 10 µm wide. You would not see it in the water. Its surface is $3.1 \times 10^{-6}$ cm², and by our count this makes 1.5 thousand million seats. In @ex:inv-how-dilute the 1 kBq of barium-140 had 1.6 thousand million atoms. *One grain of dust has a seat for nearly each of them.*

A filter is worse. A sheet of filter paper is a felt of fibres, and the water has to go past all of them. A chemist who filters a solution "to make it cleaner" may leave the trace in the paper. The narrow tip of a pipette has little glass, but it has little water, too.

::: figure fig:inv-dust {fig=p10-08-dust-and-filter width=1}
Where else a trace can hide: on a grain of dust, in the fibres of a filter, in the tip of a pipette, at the ring where the water ends. The numbers say how many seats each has.
:::

## What helps {#sec:inv-helps}

If the trouble is a free seat, then there are three ways to help. All of them make sure that the seat is taken, or that the guest does not want to sit.

- *Another guest sits first.* Acid brings hydrogen ions in great numbers. They hold on to the SiO groups and leave few of them free with a negative charge.
- *The plain element sits first.* The same metal in its usual form that does not decay is put into the bottle, in an amount that a balance can feel. It takes the seats. When the trace comes, it is a small part of a large crowd, and it does what the crowd does.
- *The guest gets a coat.* A molecule that wraps itself around the metal ion keeps it in the water. In the plastic balls there was already a little of such a molecule. With ten times as much the bright skin was gone [@park2008].

::: figure fig:inv-plain-first {fig=p10-08-plain-element-first width=1}
Three walls with the same trace. On the left all seats are free. In the middle the plain element has taken the seats before. On the right the metal ion wears a coat, a large molecule around it.
:::

The second way reaches further than the others, for it works against every loss and not only against the wall. It has a name and a price, and the next section is about both. Our three ways are ideas. How a laboratory does it, with which acid and how much, belongs to its own rules and to people who are trained.

::: check chk:inv-where-is-the-loss
@fig:inv-check-loss shows what the counter found after a solution had gone through a bottle, a filter and a pipette. The numbers are invented and are corrected for decay.

1. How much is missing from the water at the end, as a share?
2. Which part took the most?
3. A helper says: "Next time we take twice as much of the trace, then the loss is less important." What do you answer?
4. Do the parts add up to what was there at the beginning?
:::

::: figure fig:inv-check-loss {fig=p10-08-check-where-is-the-loss width=1}
For @chk:inv-where-is-the-loss. Counts per minute in each part, after the solution has passed.
:::
