---
title: Pictures, data and where to go next
---

## The pictures

A few pictures of this volume are photographs or old prints, and other people made them. Each one has a page in the folder `photos` of the repository, with its source and what we changed.

| Picture | Who made it | Licence | Where |
| --- | --- | --- | --- |
| Five pictures of melting ice, 2007 | Moussa | public domain | Chapter 4, first page |
| Sadi Carnot at 17, 1813 | an engraver whose name we do not know, after Louis-Léopold Boilly | public domain | @sec:one-carnot |
| The parts of a calorimeter, 1915 | H. C. Dickinson, Bureau of Standards | public domain | @sec:tab-bucket |
| A hand warmer, front and back, 2005 | Suricata, Wikimedia Commons | CC BY-SA 3.0 | Chapter 6, first page |
| An instant cold pack, 2019 | Donald Trung Quoc Don, Wikimedia Commons | CC BY-SA 4.0 | Chapter 6, first page |

Programs of the book drew all other pictures, and each program is in the folder `figs/P3`. A bottle, an engine or a hand is a drawing. A curve is computed or it shows measured numbers, and its caption says which. Where numbers are invented, the caption says that too. The programs have the MIT licence, and you may change them.

The text has the licence CC BY-NC-SA 4.0: share it and change it, name the source, do not sell it, and pass it on under the same terms.

## The data

The data labs, the plots and the tables use measurements of other people. Each set stands in `data/P3` with a script that gets it or checks it, the licence that we read, and a note on its errors.

| Folder | What it holds | Source |
| --- | --- | --- |
| `ammonia-mixture-1940` | the volumes of the mixture that makes ammonia, under pressure | [@kazarnovskiy1940] |
| `andrews-1869` | carbon dioxide over mercury, pressed at six temperatures | [@andrews1869] |
| `benzoic-acid-1951` | the heat capacity of a powder from the cold up | [@furukawa1951] |
| `butadiene-1945` | the heat capacity and the melting of butadiene | [@scott1945] |
| `dickinson-1915` | the heat of burning benzoic acid, run by run | [@dickinson1915] |
| `ethanol-water-1913` | the density of 24 mixtures | [@osborne1913] |
| `freezing-lowerings-1928` | how far a dissolved substance lowers the freezing point | [@hall1928] |
| `gas-heats` | the heat capacities of gases at many temperatures | [@janaf1998] |
| `gas-thermometer` | three gases in a bulb, and two liquids that get warm; computed | [@nistfluid2026] |
| `joule-1850` | falling weights and warm water | [@joule1850] |
| `joule-rubber-1859` | a strip of rubber that gets warm when it is pulled | [@joule1884] |
| `morse-1914` | the osmotic pressure of sugar water | [@morse1914] |
| `oxides` | the Gibbs energies of oxides from 298 to 1800 K | [@robie1995] |
| `real-gases` | the volumes of nine real gases; computed | [@nistgas2026] |
| `steam-paths` | steam on two ways between two states; computed | [@nistfluid2026] |
| `sulfur-1995` | sulfur, and graphite beside diamond | [@robie1995] |
| `vapour-lines` | the lines of water, carbon dioxide and other substances on the map of phases | [@nistvapour2026; @nistphase2026; @iapwsmelting2011] |
| `water-gas` | $K$ of the reaction of carbon monoxide with steam | [@wagman1945; @janaf1998] |
| `water-squeezed` | water under high pressure; computed | [@nistfluid2026] |
| `zawidzki-1900` | the pressure of each partner over a mixture | [@zawidzki1900] |

"Computed" means that a page of NIST worked the numbers out from an equation, and that this equation was fitted to the readings of many laboratories. The other folders hold readings, or tables that the authors made from readings.

The percents of ammonia of 1923 are in `data/P2/larson-dodge-1923`, for Volume P2 needed them first [@larson1923].

We are in debt to these people. Many of these numbers come from the National Bureau of Standards, which is NIST today. People there burned one powder again and again, so that every other laboratory can check its own calorimeter with it. Harmon Morse and his co-workers built cells of clay that did not crack, and half of Chapter 11 rests on them.

## The words

Each chapter ends with its own notes, where a claim or a story has its source, and with the list of the works that it cites. The wrong ideas in the boxes come from studies with students where there is such a study. A box without one says so.

## Where to go next

Not all the volumes behind these doors are written yet. The plan of the series is at github.com/tamnd/chemistry3-handbook, and it says what is ready.

- *Where do the numbers come from?* Volume P6, Statistical Thermodynamics, counts the states of molecules. It finds a heat capacity, a virial coefficient and the entropy of a gas without a calorimeter.
- *How long does it take?* Volume P4, Chemical Kinetics, begins where our word "can" ends.
- *What about ions and voltage?* Volume P7, Electrochemistry, takes the last sections of Chapters 7 and 14 as known.
- *What happens with two or three substances, or with strong brines?* Volume P18 has the maps for mixtures, and Volume P11 has the thermodynamics of solutions, up to the sea.
- *How does a factory make ammonia?* Volume T1 has the whole works, with the loop that Chapter 13 only opens.

Or go to your kitchen. Put a pan on the stove, draw a border around it, and ask what crosses it. If you can say it in one sentence, with a sign, you have the first half of this book.
