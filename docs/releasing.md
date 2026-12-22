# Releasing the handbook

A release of chemistry3-handbook is a tag `vX.Y.Z` on main with the PDF and the EPUB of each volume that has a written chapter, in English, and in Vietnamese when the volume is whole in that language. `chb release` builds the books and uploads them to GitHub.

**Today:** the release v0.1.0 has the plan, the registries, the first simulations and the data. It has no book, because no chapter is written yet, so it was made by hand with `gh release create`. The website https://chemistry3.tamnd.com has the home page, the map and the about page. `chb site deploy` updates it from a workstation, and no step on this page does that. The books will come from the releases on GitHub.

## When to release

- **Patch** `v0.x.y`: about once a day, on a day when a chapter, a figure set or a fix for readers was merged (D18). A patch takes main as it is. It does not wait for an open pull request, for a page budget or for the last small fix. On a day with nothing new for readers there is no patch.
- **Minor** `v0.x.0`: when a milestone closes. Every check is green, each chapter is whole, and the notes give the measures of each volume and the open doubts.
- Do not release from a branch. Do not release when `chb check` gives a fault on main: fix it first. Two kinds of fault do not stop a release, and the notes list them: a page budget (B001, B002), and in a patch release a chapter in progress (S002, a chapter with no notes, summary or problems yet).
- Regular releases matter more than perfect ones. A reader who finds a fault in a draft helps the project; a reader who finds no book cannot.

## The files

Each volume with at least one written chapter gets four files, with no version in the name:

- `<code>-<slug>.pdf` and `<code>-<slug>.epub`, as `P2-general-chemistry-reactions-and-energy.pdf`
- `<code>-<slug>-vi.pdf` and `<code>-<slug>-vi.epub`, as `P2-general-chemistry-reactions-and-energy-vi.pdf`

The Vietnamese files come only when every file of the volume is translated, no translation is older than its English text, and `chb check --lang vi` gives no fault in the volume. A volume whose Vietnamese is not whole goes out in English alone. After the first release, the link `https://github.com/tamnd/chemistry3-handbook/releases/latest/download/<file>` always gives the newest file.

The plan also asks for a second copy of each file with the version in its name (D4). `chb release` does not write that copy yet. The version is on the title page.

## Before the first release

These parts are not there yet. Make them once:

1. The folder `~/chemistry3/release/` on server3, with a file `env.sh` that puts pandoc, Tectonic and uv on PATH.
2. A release of chemistry3-agent whose tag is `agent_version` in `EDITION`.
3. A volume with at least one written chapter that passes `chb check`.

## Steps

1. Pick the version. Read the last tag with `git tag --sort=-v:refname | head -1`.
2. Make a branch from main, join the change notes, and open a pull request with the result:

   ```sh
   python tools/changes.py join X.Y.Z
   ```

   The script writes the section `## [X.Y.Z] - YYYY-MM-DD` at the top of the releases in `CHANGELOG.md`, with one heading for each kind of change, and removes the files of `changes/`. Give another day with `--date YYYY-MM-DD`. Read the section as a reader would, and correct its words in the pull request. A note that is merged to main while the pull request is open stays in `changes/`, and CI asks for it: reset the branch to main and join again, or leave the merge for after the release. Merge the pull request.
3. When the release needs a new chb, release chemistry3-agent first. Then open a pull request that changes `agent_version` in `EDITION`, with the result of `chb check` against the new pin. Merge it.
4. On your computer, in a checkout of chemistry3-agent at the tag that `EDITION` pins, run:

   ```sh
   uv run chb release vX.Y.Z --remote server3 --volume all --dry-run
   ```

   The command runs `chb check` and the builds on server3, in a clean clone of the handbook at main (or at the tag, if it exists), and takes back the files. With `--dry-run` it uploads nothing, and it prints where the files are.
5. Open two or three of the books and look at them: the title page, a page with a figure, a page with a table, and the Vietnamese book if there is one.
6. Run the same command without `--dry-run`. It uploads the files with `gh release create`. The notes come from the section of `CHANGELOG.md`, the table of the volumes (pages, figures and problems), the written chapters and the open issues with the label `doubt`.
7. Look at the release page. Check that each file is there and opens.

**Change notes.** Each pull request adds a small file `changes/<number or branch>.md` with one line for each change, and nobody edits `CHANGELOG.md` by hand, so that many writers can work at the same time (D22). [changes/README.md](../changes/README.md) has the form. `tools/changes.py check` runs in CI and fails on a pull request with no note. `chb release` reads only `CHANGELOG.md`, so the notes are joined in step 2, before it runs.

## Rules

- Release only from server3. The three projects share it, so their jobs take turns: look at the load first. Other builds of chemistry books run on server4, in the folder `~/chemistry3/`, with few jobs. Never build a book on a laptop, and rent no hosts.
- The server needs no GitHub login and no secret. Only your computer runs `gh`.
- On a loaded server, set `CHB_JOBS=2` in `~/chemistry3/release/env.sh`, and the builds run one or two at a time.
- A tag that is on another commit stops the release. Pick the next version.
- A release that exists on the same commit gets its files and notes replaced. Use this to fix a bad upload.
- A fault in a safety text is not a small fault. Fix it at once and make a patch release the same day ([writing.md](writing.md) has the rules for safety).

## Prebuild the books

A release builds only the books whose inputs changed, and takes the others from the book store of chb. `scripts/prebuild.sh` fills that store before the release: run it after merges, and `chb release` then takes most books from the store at once.

```sh
scripts/prebuild.sh --version 0.4.1             # main, in English and Vietnamese, all the volumes with a chapter
scripts/prebuild.sh --version 0.4.1 --langs en  # English only
```

The script makes a clean clone of the handbook at main in its work folder (`$CHB_PREBUILD_DIR`, else `$XDG_CACHE_HOME/chb/prebuild`) and runs `chb build` in each language. It fills the book store `$CHB_BOOK_DIR`, else `$XDG_CACHE_HOME/chb/books`. Only one prebuild runs at a time in a work folder.

Give the version of the next release with `--version`, without the `v`. A book from the store keeps the version and the date that its build printed in it. When the release is on another day, give its date with `--date` too.

A prebuild helps a release only when both use the same book store and the same chb. The key of a book has the modules of chb that write it, so a new chb builds each book again once.

- `chb release --remote server3` builds in `~/chemistry3/release/` with `XDG_CACHE_HOME=~/chemistry3/release/cache` and the environment of `~/chemistry3/release/env.sh`, and with the chb that it copies to `~/chemistry3/release/agent`. A prebuild for that release runs on server3 with the same three: `. ~/chemistry3/release/env.sh; XDG_CACHE_HOME=~/chemistry3/release/cache CHB_AGENT=~/chemistry3/release/agent scripts/prebuild.sh --version 0.4.1`. Only the person who releases runs it there.
- A prebuild with another store or another chb does not help that release. It still checks that the books of main build.
