# Security

This repository holds the text of the handbook, the figure programs, the Go simulations, the data scripts and the code examples. It has no server code and no secrets.

## Report a problem

If you find a security problem, for example a figure program, a simulation or a data script that runs unsafe code or downloads from an unsafe place, or a file that contains a secret, do not open a public issue. Report it in private to the owner of the repository (tamnd on GitHub), with the "Report a vulnerability" button on the Security tab when it is there. Give the file, the commit and the steps to see the problem.

We answer within seven days and fix a confirmed problem in the next patch release.

## Safety of the labs

A lab that can hurt someone is not a security problem, but it is urgent. Open an issue with the "Safety" template, or with the label `safety`, as soon as you see it. We answer it before other issues, and we take the lab out of the next release until it is safe.

If a page of the books gives information that helps to make a weapon, an explosive, a poison or an illegal drug, report it in private as above, and do not quote it in a public issue. The line is in `docs/plan/52-hazard-policy.md`.

## Scope

The tools that read this repository (the builder `chb`, the figure package and the templates) are in tamnd/chemistry3-agent. Report a problem in the tools there.

An error in the chemistry is not a security problem: open an issue with the label `doubt` or use the "Fix" template.
