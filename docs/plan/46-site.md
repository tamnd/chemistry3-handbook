# The website

This file gives the web edition of Chemistry 3.0. It is built by `chb site build` from the same source as the PDF and the EPUB, so that the editions never disagree. It uses the reader, the search, the themes and the deploy of the sister sites. This file gives only what is new.

## Address and deploy

The site is at https://chemistry3.tamnd.com. The author approved the address on 2026-12-22 (51-open-questions.md, A5). A Cloudflare Worker `chemistry3` serves static assets only: no request runs code, so the daily limit of Worker requests does not apply. `chb site deploy` builds the site, checks it and uploads it from a workstation. The repositories hold no Cloudflare secret.

## The pages

| Page | What it shows |
| --- | --- |
| Landing | A bookshelf of the 12 shelves; three doors: "with a child", "start again", "I need one subject"; the newest release |
| Shelf | The volumes in reading order, with level, prerequisites and status |
| Volume | Why read it, the contents, the kit, the prerequisites with links, the downloads |
| Chapter | The text, the figures, the moving figures, the labs, the problems with hidden hints and solutions, the Lean boxes |
| Paths | The reading paths of roadmap/paths.md, with the status of each volume |
| Elements | The periodic table as a door into the books: each element with its story, its colour, its uses and the sections that treat it |
| Substances | Each record: name in two languages, structure in 2D and 3D, hazards, and where the books use it |
| Reactions | The reactions of the books by type, each with its mechanism and home |
| Labs | All home labs, sorted by level, kit, time and "tested by"; all data labs by source |
| Pictures | A gallery of all figures, with search; each figure can be used again under the licence |
| Constants and tables | The registries, with source and version |
| Glossary | The terms in English and Vietnamese |
| Status | What is released, what is in progress, the open doubts |

## What is new for chemistry

**Molecules in 3D.** Each named molecule of a chapter turns on a touch, from its record. The viewer loads only when the reader asks for it, and a still picture stands there until then. The reader can switch between sticks, balls and space-filling, and can show the charge surface. Text beside it gives the same facts in words for a reader who cannot see it.

**The three views move together.** In a three-views figure one slider changes the beaker, the particles and the graph at the same time.

**Structures and equations are text.** A screen reader reads "two H two plus O two gives two H two O", not a picture. The structure has its name and a short description.

**The lab page works at the table.** Large type, one step on the screen at a time, a timer, a table to fill in. The readings stay in the browser of the reader. A reader can send them to the project only by an issue form that they fill in themselves.

**The phone as a colorimeter.** A page reads the colour of a spot in a photograph and plots the calibration line. The photograph never leaves the phone.

**Dates.** Graduate and research volumes show their `state` month at the top of each chapter.

## Size and speed

Targets for a chapter page on a mid-range phone on 4G: text readable within 2 seconds, no layout shift, under 1 MB before a moving figure starts. A chapter with 40 figures needs care: figures below the first screen load as the reader comes near them, and the SVG files are small (a target of 30 kB, a limit of 150 kB). WebAssembly bundles and the viewer are shared and load on request.

## Accessibility

MathML with a text alternative, alt text for every figure, enough contrast in both themes, all controls from the keyboard, no meaning by colour alone, and every animation can stop. Elementary volumes have a "read to me" view with large pictures and short lines, made for a tablet between a parent and a child.
