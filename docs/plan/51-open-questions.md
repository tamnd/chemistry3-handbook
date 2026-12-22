# Open questions

This file lists the decisions that the author must still make, with a recommendation for each. Work does not stop for them: until the answer, the plan follows the recommendation where that can be undone, and does nothing where it cannot (Q8).

| # | Question | Options | Recommendation | Blocks |
| --- | --- | --- | --- | --- |
| Q2 | Who reads as a chemist in phase 1 | A chemist known to the author; volunteers through the repository; reviewer agents, then the author | A chemist or a chemistry teacher for P1 and P2 | v0.5.0 |
| Q3 | The five readers of the sample chapter | Friends and family of the author with little chemistry; an open call | Two who fear chemistry, one student, one teacher, one teenager | v0.4.0 |
| Q4 | Who tests the home labs | The author buys the pharmacy and measuring kits (about 40 US dollars); readers test; both | Both. Until then the labs carry the mark "not yet tested by a person" | v0.5.0 |
| Q5 | The order of the pilot | P1 then P2, with the sample chapter from P2; O1 first, because the need is greatest | P1 then P2: all others stand on them | Phase 1 |
| Q6 | How the server time is shared with Physics 3.0 and Math 3.0 | Fixed hours for each project on server3; first come, first served; chemistry on server4 | Chemistry builds on server4 in its own folder with few jobs, and uses server3 for releases | v0.1.0 |
| Q7 | Vietnamese names of elements | The names of the programme of 2018, thirteen in Vietnamese and the rest in English, with the other name at first use (the plan); the old names in volumes for adults | The names of the programme of 2018 everywhere. A person buys or borrows TCVN 5529:2010 and 5530:2010 and checks the list | The glossary |
| Q8 | Statements offered to Mathlib, Physlib or other Lean projects | Offer each that fits; keep all here | Offer, with the author's approval for each one | Nothing |
| Q9 | School volumes: by topic (the plan) or by grade | By topic, with maps for each curriculum; by grade for one country | By topic | The school track |
| Q10 | Photographs: only open archives, or also photographs made for the project | Open archives; the author and test readers photograph their own labs | Both. Real photographs of real kitchen tables make the books human | v0.4.0 |
| Q11 | Terms that a machine could not read | A person reads the terms of CK-12, Khan Academy, PhET, Materials Project, NMRShiftDB2, EMDB and the Active Thermochemical Tables, and the rules of the RSC and the ACS for degrees | Until then these are linked and not copied | Data sets that need them |
| Q12 | Tables of NIST Standard Reference Data | Ask NIST in writing for permission; do without | Ask. Until the answer, single values with a citation | Nothing |

## Answered

| # | Question | Date | Answer |
| --- | --- | --- | --- |
| A1 | The names of the repositories | 2026-12 | `chemistry3-handbook`, `chemistry3-lean`, `chemistry3-agent`, `chemistry3`, public like those of the sister projects |
| A2 | The licences | 2026-12 | As the sister projects: CC BY-NC-SA 4.0 for text and figures, MIT for code, Apache 2.0 for the Lean source |
| A3 | Home labs that no person has done yet | 2026-12 | Readings made by a program are allowed for practice when they carry the word "simulated"; the lab carries the mark "not yet tested by a person". The author accepted this rule for Physics 3.0, and Chemistry 3.0 follows it |
| A4 | Research on explosives | 2026-12 | No research volume; section 50 of Chemical Abstracts is the one written exception (52-hazard-policy.md) |
| A5 | The website: the address chemistry3.tamnd.com on the Cloudflare Worker `chemistry3` (this was Q1) | 2026-12-22 | Approved. The home page, the map and the about page are online from that day, and the chapters follow when they are written |
