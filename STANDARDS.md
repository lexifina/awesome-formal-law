# Shared standards (draft 0.1)

The projects in this index check law in different ways and report what they find in different shapes, so one project's findings cannot yet be compared with another's or added to them.
Below are seven proposals. Each can be adopted in a day.
Discuss them in [issues](../../issues); they change when the projects using them agree.

## 1. Describe the project

Put a `formalisation.json` at the root of the repository, so this index and other tools can read what a project covers without reading its README.

| Field | Example | Meaning |
|---|---|---|
| `jurisdiction` | `"CA-QC"` | ISO 3166 code (country, or `-` and subdivision); a city adds its name: `"CA-QC Montréal"` |
| `scope` | `["statutes", "regulations"]` | any of `constitution`, `statutes`, `regulations`, `bylaws`, `treaties`, `case-law`, `tax`, `benefits`, `criminal`, `civil` |
| `as_of` | `"2026-12-08"` | the date the law is stated at |
| `sources` | `[{"url": "…", "retrieved": "2026-12-08", "sha256": "…"}]` | every official source, pinned |
| `levels` | `["structure", "references", "rules"]` | what is formalised: `structure` (provisions and numbering), `references` (cross-references), `rules` (what a provision requires or computes), `judgment` (how courts apply it) |
| `prover` | `"lean 4.35.0"` | prover or language and version |
| `results` | `"results/"` | where the findings are, in the shape of section 4 |
| `licence` | `{"code": "MIT", "data": "CC0-1.0"}` | for code and for data |

## 2. Type faults the same way

Use five families. Each answers one question a reader asks of a fault.

| Family | Question | Kinds |
|---|---|---|
| reference | Does the citation lead where it should? | `danglingRef` (cites what does not exist), `refToInactive` (cites what is repealed or moved), `wrongReference` (exists, but cannot be the one meant) |
| numbering | Is the law's own numbering sound? | `duplicateDesignation`, `designationGap` |
| wording | Are the words as meant? The meaning is still clear. | `wrongWord`, `missingWord`, `extraWord`, `punctuation`, `figureSlip` |
| logic | Read as meant, does the law work? | `contradiction`, `gap`, `impossibleRule`, `circular`, `conflictingDefinition`, `invertedRule` |
| outdated | Has the law been overtaken? | `expired`, `staleName`, `heldUnconstitutional` |

Keep your own kinds if they say more, and map each to a family.

## 3. Say how each fault is known

Give every fault a `basis`:

- **proved**: a theorem checked by the kernel from the official text, such as a cited section being absent from its title's index;
- **mechanical**: found by a program or an official note, not proved;
- **reading**: found by reading the words, and kept only when a second, independent reading agrees.

A reading is never marked proved. Report counts by family and basis.

## 4. Publish results in one shape

- `results/faults.csv` and `results/faults.jsonl`: one row per fault;
- `results/summary.json`: counts by family, kind and basis.

Use at least these columns: `id`, `family`, `kind`, `basis`, `citation`, `official_url`, `words` (the exact quote), `target_citation`, `explanation`, `lean_decl`, `as_of`.

## 5. Measure precision, recall and predictive power

**Precision.** Draw a random sample from each family and basis (100 faults, or all of them if there are fewer). Check each by hand against the official text. Publish the sample with the verdicts in `results/checked-sample.csv` (`id`, `verdict` = right / wrong / unsure, `note`, `checked_by`, `date`), and report precision with its 95% interval.

**Recall.** Use one of two methods, or both:

- **seeded faults:** break a copy of the corpus in known ways (delete a cited section, duplicate a number, change a figure), run the checks, and report the share caught for each kind;
- **gold sets:** faults confirmed by hand, or corrected by the legislature, kept here per jurisdiction (`gold/<ISO>.csv`, planned). Each project reports how many of its jurisdiction's gold faults it finds.

**Predictive power.** Let the legislature act as referee.

1. Run the checks on the law as it stood at an earlier date. Histories of law kept in git, such as [global-law](https://github.com/lexifina/global-law), make this a checkout.
2. See which flagged provisions were later amended at the flagged words, and which were repealed.
3. Report the share of each at 1, 5 and 10 years, by family. Compare it with the same share for provisions that were not flagged.

A check whose flags are corrected more often than the base rate predicts the legislature's own fixes.

**Negative controls.** Ship false claims that the kernel must reject, so that a check which proves nothing is caught.

## 6. State the trust base

Give the prover version and the axioms used (`#print axioms` in Lean). Say whether any `sorry` remains, and whether `native_decide` or another step that trusts compiled code is used.

## 7. Pin the sources

Record a hash and the retrieval date for every source file, so a result can be traced to the exact text it was found in.

## Next: one shared kernel

Each project now defines its own provision, reference and fault types. A small shared Lean library (provision, designation, reference, status, fault, basis) would let tools work across jurisdictions. If you would like to help shape it, open an issue.
