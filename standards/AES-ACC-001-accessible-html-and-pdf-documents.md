# AES-ACC-001: Accessible HTML and PDF Documents

Status: Proposed
Version: 0.1
Owner: AES
Decision: [ADR-0005](../adr/ADR-0005-AES-ACC-001-accessible-documents.md)
Authority: Catylist ADR-002; Catylist Code of Conduct Law 6 (evidence)
Implemented by: AEMS (`docs/engineering/AES-ACC-001-reporting-plan.md`), report-only
Scope: HTML pages and PDF files that Catalyst project-owned repositories
publish or release

## Purpose

People have a right to read what these projects publish, in the way that works
for them. This standard sets a floor, taken from U.S. Section 508, and a higher
bar that reflects the owner's accessibility principles. Section 508 binds U.S.
federal agencies. These projects choose to meet it.

## Principles

1. **Born accessible.** Accessibility is part of making the file, not a repair
   made after someone complains.
2. **The file itself.** An accessible copy elsewhere does not excuse an
   inaccessible file. An alternative is allowed only where direct access truly
   cannot be achieved, and the reason is recorded.
3. **A floor, not a ceiling.** Section 508 is the least that is acceptable.
4. **The reader's own tools.** Files work with speech, braille, large text,
   high contrast, keyboards, switches and voice control.
5. **Open text.** Readers can take the text out and use it in another tool.
6. **Honest claims.** Nobody calls a file accessible on a machine's word.
7. **It stays true.** Accessibility is kept through every change, and rules
   follow current standards.

## Rule Levels

- MUST: violation blocks release unless waived, once the owner has approved
  enforcement for the repository.
- SHOULD: expected default; deviation requires a recorded reason.

Until enforcement is approved, every rule is reported only.

## Floor

- HTML and PDF files MUST meet WCAG 2.0 Levels A and AA, as Section 508
  (E205.4) requires. The exceptions E205.4 gives non-web documents may be used
  only at this level.
- Security settings MUST NOT keep assistive technology out of a file.

## Catalyst Bar

- HTML MUST meet WCAG 2.2 Levels A and AA.
- A PDF MUST be tagged and SHOULD conform to PDF/UA (ISO 14289).
- Text MUST be real text that can be selected, copied and read by software.
- Mathematics MUST have a spoken form, and SHOULD carry MathML.
- Text MUST NOT be cut off when a reader doubles the text size alone.
- Pages MUST respect the reader's reduced-motion setting.
- Pages MUST be readable without a mouse, and SHOULD be readable without
  scripts.
- A PDF of 10 pages or more MUST have bookmarks.

## Reading Comfort

Body text SHOULD be at least 16 px on screen or 12 pt in print, with line
spacing of about 1.5 or more, lines of about 65 characters, a straight left
edge and an uneven right one. Long passages SHOULD NOT be slanted or in all
capitals. Links SHOULD say where they go.

## Checks by People

Software finds only some barriers. Before a first release, and after a major
change, a person MUST:

- listen to the file with a screen reader, such as VoiceOver, TalkBack or NVDA;
- complete every task with the keyboard alone;
- read it at 200 percent or larger, and in high contrast;
- confirm that text alternatives are true and useful; and
- check braille output where the file has mathematics, tables or symbols.

The record names who checked, when, what they used and what they found. People
with disabilities SHOULD take part, and their findings outrank a clean scan.

## Claims

- No file or project may be called accessible, compliant or conformant from
  automated results alone.
- A file with an open failure, waived or not, MUST NOT be called accessible.
- Published sites SHOULD carry a short statement of what was checked, what is
  known to be wrong and how to report a barrier.

## Waivers

A waiver covers one check in one file. It names an owner, a reason, a plan and
an expiry date no more than a year away. It stays visible in every report, and
the failure returns when it expires.

## Phase-In

| Files | Expected |
|---|---|
| New or substantially changed | When enforcement is approved for the repository |
| Existing, still published | Within 24 months of adoption |
| Existing, archived | Within 36 months, or on request before then |

Files made by others and kept as sources are reported but are not failures of
this standard. A project's own edition of such a file is covered.

## Verification

AEMS runs the automated checks. A missing tool, an unreadable file or an empty
scan is `indeterminate`, never a pass. Every report MUST name each standard and
edition it checked, the criteria or clauses tested, what was not checked, and
the checks that still need a person.

## External Standards

| Standard | Use here |
|---|---|
| Revised Section 508, 36 CFR 1194 (E205.4) | Source of the floor |
| WCAG 2.0 (W3C, 2008) | The floor for HTML and PDF |
| WCAG 2.2 (W3C, 2023; ISO/IEC 40500:2025) | The higher bar for HTML |
| PDF/UA-1 (ISO 14289-1:2014) and PDF/UA-2 (ISO 14289-2:2024) | The higher bar for PDF |
| EN 301 549 | European counterpart, watched for changes |
| Matterhorn Protocol (PDF Association) | Splits PDF/UA checks between software and people |

These sources inform the rules. Naming them claims no conformance.
