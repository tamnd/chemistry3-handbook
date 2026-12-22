# Concepts

This folder holds the concept registry: one file for each shelf, as `concepts/P.yaml` for shelf P. A volume adds its concepts in a pull request before its chapters start, or with the chapter that is their home. Each file starts with a few core concepts of its first volumes; the writers add the rest.

Each concept has one home: the section that defines it, with the term in bold. A later volume recalls the concept with a reference to its home, as `[[rate-constant]]`, and does not define it again. `chb check` compares the registry with the bold terms in the text, with the `concepts` list of each `chapter.yaml`, and with the reading paths.

An entry looks like this:

```yaml
- id: rate-constant
  term:
    en: rate constant
    vi: hằng số tốc độ phản ứng
  forms:
    en: [rate constants]
  home: P2/06-how-fast/03-how-an-order-is-found
  prerequisites: [rate-of-reaction]
  lean: Chemistry3.P2.IsFirstOrder
```

| Field | Meaning |
| --- | --- |
| `id` | small letters, digits and hyphens; unique in all shelves |
| `term` | the term in each language; `en` is required, and `vi` is the term of `i18n/vi/glossary.yaml` |
| `reading` | the reading of the term, for a language that needs one |
| `forms` | the other forms of the term in the text, as plurals |
| `home` | `CODE/NN-chapter/NN-section`; a home with only the chapter folder is the opening of the chapter |
| `prerequisites` | the ids of the concepts that the definition uses; the graph has no cycle |
| `lean` | the Lean name of the definition in Chemistry 3.0 or in Physlib |
| `mathlib` | the Mathlib name, for a mathematical concept |
| `first_met` | the school volume where the reader meets the idea first, when the home is in a university volume |

No other field is allowed. A concept with no home is a promise: the text names it only with a forward reference, as `[[partition-function>]]`, until a volume gives the home. A concept with no sure Vietnamese term has no `vi` until the glossary fixes one ([docs/languages.md](../docs/languages.md), section 4).

A concept of mathematics (derivative, matrix, eigenvalue) has its home in Math 3.0, and a general concept of physics (force, electric field, heat) has its home in Physics 3.0. They are not registered here. The text names them with the volume code, as `math3:N1` or `physics3:T1`.

The full rules are in [docs/content-format.md](../docs/content-format.md) (section 8) and [docs/languages.md](../docs/languages.md) (section 4).
