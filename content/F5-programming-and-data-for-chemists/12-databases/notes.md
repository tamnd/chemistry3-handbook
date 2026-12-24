---
title: Notes
---

## History

::: note {for=history}
The pages of rules began with a problem of the young web. Martijn Koster wrote the first form in 1994, and for 28 years people simply agreed on it. In September 2022 it became a standard with a number, RFC 9309 [@rfc9309]. It says itself that it is no way to lock a door.

The Crystallography Open Database began in 2003. Its founders wanted that everybody can use crystal data for free [@grazulis2012]. Other groups had the same thought for other data. MassBank, for example, collects mass spectra that many laboratories give away [@horai2010]. Of that paper we read only the abstract.

The CAS numbers are older than all of this. You met them in @sec:smi-cas, with the reason for the last digit.
:::

## For teachers

::: note {for=teachers}
No computer is needed for this chapter. All outputs are printed, and the envelope of @sec:dbs-check-digit is the best beginning in any case. Give half of the class right numbers and the other half numbers with a swap, and let them exchange.

The practice server can be played without a computer too. One learner is the server and has the card with the five kinds of answers. The others come to the desk one by one with a slip of paper. A fourth learner writes the log. After ten minutes the log tells who came too often.

The idea behind @mis:dbs-in-the-database is our own guess from the paper of Fourches and his colleagues. It counts errors in databases, but it did not ask learners what they believe [@fourches2010]. For @mis:dbs-two-is-proof we found no study.

If a class does step 7 of the lab, one computer asks and not thirty. Thirty computers behind one school line look like one impolite program. The lab is not yet tested by a person.
:::

## Where the numbers come from

- *The register.* The count of substances is from the page of CAS [@cas2026].
- *Ice.* The file of entry 1538173 is in `data/F1/cod-1538173-ice`, with its licence and its date. It goes back to Goto, Hondoh and Mae [@goto1990]. Of their paper we read only the abstract. It has the temperature and the bond of 0.82 Å. The density of ice at 0 °C is computed from the formula of the IAPWS [@iapws2009]. The densities of water are from the NIST Chemistry WebBook [@nistfluid2026].
- *Salt and quartz.* The edge of the cell of salt is from Swanson and Fuyat [@swanson1953], and its density from PubChem [@pubchemsalt2026]. The cell and the density of quartz are from the Handbook of Mineralogy [@handbookquartz].
- *Solubility.* Salt and sugar are from PubChem [@pubchemsolubility2026].
- *Boiling points.* The alkanes of @fig:dbs-outlier and the alcohols of @exr:dbs-alcohols are the means in `data/O1/families-nist`, from the NIST Chemistry WebBook. In each row we changed one value, and the page says so.
- *Errors in databases.* The numbers in @sec:dbs-way are from one paper that collects the counts of others [@fourches2010].
- *Outputs.* Every output on these pages was printed by the programs in `examples/F5`, on one computer with Linux and Go 1.26.5. The times in the log differ a little from run to run. The sums, the densities and the queue were computed once more with a program in another language.
- *Invented.* The lists of water samples, the practice server and its records, the two shops, the cupboard of the school, the four programs at the door, and all persons.

## Where it goes

Volume F9 looks for structures in place of numbers, and it cleans lists that are much longer than ours. In Volume F3 you learn what to do when two measured values differ and both are honest. In Volume P3 you can see how one table of heats is made from hundreds of reactions, so that the sums of @exr:dbs-sign fit everywhere.

## Talk about it

1. You find a wrong number in a large database, and it takes you an hour to prove it. Do you write to them? What would make it easier?
2. A free service has no page of rules and no word about programs. Is everything allowed then?
3. Three people check the same list, one after the other. Is that better than one person who checks it three times? What if the second person knows what the first one found?
4. Should a database throw away a record as soon as somebody shows that it is wrong?
