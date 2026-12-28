# Releasing the handbook

A release of chemistry3-handbook is a tag `vX.Y.Z` with the PDF and the EPUB of each volume that has a written chapter, in English, and in Vietnamese when the volume is whole in that language. The workflow [books.yml](../.github/workflows/books.yml) builds the books and makes the release when the tag is pushed.

**Two places have the books:**

- The [releases](https://github.com/tamnd/chemistry3-handbook/releases) have a version and do not change.
- The prerelease [draft](https://github.com/tamnd/chemistry3-handbook/releases/tag/draft) has the books of the newest text on main, in English. The same workflow replaces its files after each change of the text, and nobody has to do anything for it.

The release v0.1.0 has no book, because no chapter was on main. A chapter now comes to main a section at a time: in a draft volume a missing part of a chapter is a warning (S002). So the text reaches the readers when it is ready, and not when the whole chapter is.

The website is separate: `chb site deploy` updates https://chemistry3.tamnd.com from a workstation. The workflow [site.yml](../.github/workflows/site.yml) builds the whole website with its checks before the tag of a patch release, and it deploys nothing. At the tag it runs again and keeps the built website for 7 days as the artifact `website-vX.Y.Z.tar.zst`, whose `version.json` names the tag. A workstation with little free disk can put this folder online with no build. It finds faults that `chb check` does not see, such as a sign that KaTeX does not take or a link to a place that is gone.

**The patch of the day needs nobody.** The workflow [release.yml](../.github/workflows/release.yml) runs each day at 22:17 UTC. When the text, the figures or the data of a book changed since the last tag, it joins the change notes on a branch, runs CI and the full build of the website on the branch, merges it with a pull request, tags the commit that it tested and waits for the books. Other pull requests can come to main at the same time. Such a change is not in the books of the release, because nothing tested it together with the rest. The change and its note are in the next release. When CI or the build of the website is red, it stops, and main has a fault to repair. When an issue with the label `safety` is open, it stops as well and names the issue, because a sentence that can hurt a reader must not go into a book. Start it by hand for a release on the spot: `gh workflow run release.yml`. When CI stopped at one fault and main has moved on since, make a branch from the commit that was tested, bring the repair to it, and name it: `gh workflow run release.yml -f base=BRANCH`. The release then holds nothing new that nobody tested. Before CI starts, the summary of the run names the files that changed both in the release and on main. When the pull request of the release does not merge, a second one brings only the new section of `CHANGELOG.md` to main and removes the notes that the release used (`python tools/changes.py carry`). A note that changed on main in the meantime stays there for the next release. The tag goes on the tested commit, and CI does not run again. When the second pull request does not merge either, the run stops and names the tested commit: do these steps by hand and tag that commit. `scripts/patch-release.sh --dry-run` says what it would release. It also joins the change notes in a folder that it throws away, and asks GitHub whether it may push. `gh workflow run release.yml -f dry=true` does the same on GitHub, with the rights of the real run, so that a fault in the workflow shows before the night. The setting "Allow GitHub Actions to create and approve pull requests" of the repository must be on.

## When to release

- **Patch** `v0.x.y`: about once a day, on a day when a chapter, a figure set or a fix for readers was merged (D18). A patch takes main as it is. It does not wait for an open pull request, for a page budget or for the last small fix. On a day with nothing new for readers there is no patch.
- **Minor** `v0.x.0`: when a milestone closes. Every check is green, each chapter is whole, and the notes give the measures of each volume and the open doubts.
- Do not release from a branch. Do not release when `chb check` gives a fault on main: fix it first. Two kinds of fault do not stop a release, and the notes list them: a page budget (B001, B002), and in a patch release a chapter in progress (S002, a chapter with no notes, summary or problems yet).
- Safety comes before a regular release. Somebody reads the new text for safety only before it goes out: as a curious reader of 14 who does what a sentence says before reading the next one. Each place that can hurt gets an issue with the label `safety`, and the release waits until the issue is closed.
- Regular releases matter more than perfect ones. A reader who finds a fault in a draft helps the project; a reader who finds no book cannot.

## The emergency number in the Vietnamese books

The Vietnamese safety boxes say "gọi 115, và nếu không gọi được thì gọi 113". Viet Nam is joining 113, 114 and 115 into the one number 113 (rule 7 of [47-languages.md](plan/47-languages.md)). Before each release with a Vietnamese book, somebody looks whether 115 still works, and adds a row here. When the last row is older than a change of the law, or when 115 stops, open an issue with the label `safety`: the release then waits.

| Day | What was read | Result | Look again |
| --- | --- | --- | --- |
| 28 December 2026 | The text of [Decision 1166/QĐ-TTg](https://luatvietnam.vn/thong-tin/quyet-dinh-1166-qd-ttg-2026-phe-duyet-de-an-tich-hop-so-dich-vu-khan-cap-439306-d1.html) of 29 June 2026, whole, with its annex, in the copy of LuatVietnam | The line agrees with it. All three numbers work until the change is complete, and the calls are led to 113. No day for the end of 115 | From 1 January 2027, when two changed laws are planned to begin, and in any case before 1 August 2027 |

## The files

Each volume with at least one written chapter gets four files, with no version in the name:

- `<code>-<slug>.pdf` and `<code>-<slug>.epub`, as `P2-general-chemistry-reactions-and-energy.pdf`
- `<code>-<slug>-vi.pdf` and `<code>-<slug>-vi.epub`, as `P2-general-chemistry-reactions-and-energy-vi.pdf`

The Vietnamese files come only when every file of the volume is translated, no translation is older than its English text, and `chb check --lang vi` gives no fault in the volume. A volume whose Vietnamese is not whole goes out in English alone. To keep back a volume that is whole but still being read, write its code on a line of `i18n/vi/hold.txt` on `main`, with the reason after `#`, and take the line away when the volume is ready. The workflow runs `scripts/hold-translations.sh` before the books, and the notes of the release then say "not included: 1 missing" for this volume. The website still shows the pages, as it shows each translated chapter. After the first release, the link `https://github.com/tamnd/chemistry3-handbook/releases/latest/download/<file>` always gives the newest file.

One more file has the programs of the books: `chemistry3-examples-vX.Y.Z.zip`, with `examples/`, `elements.yaml`, the data folders that the programs or the text of F5 name, their licences and `examples/README.md`. A reader of F5 needs only this file and not the whole repository. `scripts/examples-zip.sh vX.Y.Z FILE.zip` makes it from the tag, and the workflow adds it to the release after the books. `scripts/examples-zip.sh --test` unpacks it in an empty folder and runs `go vet` and `go test` there; `scripts/ci.sh` does this too. After a release by hand, make the file and add it with `gh release upload`.

The plan also asks for a second copy of each file with the version in its name (D4). `chb release` does not write that copy yet. The version is on the title page.

## Steps for a release by a person

A minor release takes these steps. So does a patch whose notes need the hand of a person.

1. Pick the version. Read the last tag with `git tag --sort=-v:refname | head -1`.
2. Make a branch from main, join the change notes, and open a pull request with the result:

   ```sh
   python tools/changes.py join X.Y.Z
   ```

   The script writes the section `## [X.Y.Z] - YYYY-MM-DD` at the top of the releases in `CHANGELOG.md`, with one heading for each kind of change, and removes the files of `changes/`. Give another day with `--date YYYY-MM-DD`. Read the section as a reader would, and correct its words in the pull request. A note that is merged to main while the pull request is open stays in `changes/`, and CI asks for it: reset the branch to main and join again, or leave the merge for after the release. Merge the pull request.
3. When the release needs a new chb, release chemistry3-agent first. Then open a pull request that changes `agent_version` in `EDITION`, with the result of `chb check` against the new pin. Merge it.
4. Open the books of the prerelease `draft` and look at them: the title page, a page with a figure, a page with a table. The date in its notes shows whether they have the newest text.
5. Build the website at main with `gh workflow run site.yml`, and wait until it is green. Read the list of the moving figures in the summary of the run and the pictures in its artifact `figures`: `chb site figures` opens each of them in Chrome, in English and in Vietnamese, and moves its sliders. A fault makes the run red. Then push the tag:

   ```sh
   git fetch && git tag -a vX.Y.Z -m "Chemistry 3.0 vX.Y.Z" origin/main && git push origin vX.Y.Z
   ```

   The workflow runs `chb release vX.Y.Z`: the checks, the books in English and in each whole translation, and the notes. The notes come from the section of `CHANGELOG.md`, the table of the volumes (pages, figures and problems), the written chapters and the open issues with the label `doubt`.
6. Look at the release page. Check that each file is there and opens. When the workflow failed for a reason outside the text, run it again: a release on the same commit gets its files and notes replaced. A second run at the tag uses the workflow file of the tag. When that file had the fault, such as a time limit that is too short, start the file of `main` for the tag: `gh workflow run books.yml -f tag=vX.Y.Z` for the books and `gh workflow run site.yml -f tag=vX.Y.Z` for the packed website. When only the last step of Books failed, the run keeps the built books for three days as the file `books-vX.Y.Z` on its page.

**By hand.** When GitHub Actions does not work, `uv run chb release vX.Y.Z --remote server3` from a checkout of chemistry3-agent does the same work on server3 and uploads from your computer. It needs the folder `~/chemistry3/release/` there, with a file `env.sh` that puts pandoc, Tectonic, poppler and uv on PATH. That folder does not exist yet.

**Change notes.** Each pull request adds a small file `changes/<number or branch>.md` with one line for each change, and nobody edits `CHANGELOG.md` by hand, so that many writers can work at the same time (D22). [changes/README.md](../changes/README.md) has the form. `tools/changes.py check` runs in CI and fails on a pull request with no note. `chb release` reads only `CHANGELOG.md`, so the notes are joined in step 2, before it runs.

## Rules

- The workflow makes the releases. Never build a book on a laptop, and rent no hosts. A build by hand runs on server3 or server4 with few jobs, because other projects share them.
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
