# Change notes

Each pull request adds one small file to this folder, and nobody edits `CHANGELOG.md` by hand. So two pull requests never change the same line. The release joins the files ([docs/releasing.md](../docs/releasing.md)).

The name of the file is the number of the issue or the pull request, or the name of the branch: `31.md` or `p2-plan.md`. It has small letters, digits, dots and hyphens. The file has one line for each change:

```markdown
- Added: The records of 40 salts, with the names in English and Vietnamese.
- Fixed: The sign of the enthalpy in Example 3.4 of P2.
- Changed: Breaking: The concept `rate-law` has its home in P2, chapter 6.
```

| Kind | Use it for |
| --- | --- |
| `Safety` | a change to a safety box, a material or a rule of the hazard policy |
| `Added` | something new |
| `Changed` | something that is different now |
| `Fixed` | an error that is gone |
| `Removed` | something that is no longer there |

Write for a reader of the books, in one or two short sentences. Say "Breaking:" when a released label, a concept home, a quantity symbol or a volume code changes.

`python tools/changes.py check` reads the files. In CI the same script fails when a pull request has no note, or when it edits `CHANGELOG.md`. The updates of dependabot need no note.
