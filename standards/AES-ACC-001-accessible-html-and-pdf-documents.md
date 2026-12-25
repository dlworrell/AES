# AES-ACC-001: Accessible Documents and Conversions

Status: Proposed
Version: 0.2.1
Owner: AES
Decision: [ADR-0005](../adr/ADR-0005-AES-ACC-001-accessible-documents.md)
Authority: Catylist ADR-002; Catylist Code of Conduct Law 6 (evidence)
Implemented by: AEMS (`docs/engineering/AES-ACC-001-reporting-plan.md`), report-only
Scope: HTML, PDF, EPUB and Word files that Catalyst project-owned repositories
publish or release, and the tools that convert one document format to another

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

8. **Nothing lost silently.** When a document changes format, everything in it
   either comes through or is listed as missing.

## Rule Levels

- MUST: violation blocks release unless waived, once the owner has approved
  enforcement for the repository.
- SHOULD: expected default; deviation requires a recorded reason.

Until enforcement is approved, every rule is reported only.

## Floor

- HTML, PDF, EPUB and Word files MUST meet WCAG 2.0 Levels A and AA, as
  Section 508 (E205.4) requires. The exceptions E205.4 gives non-web documents may be used
  only at this level.
- Security settings MUST NOT keep assistive technology out of a file.

## Catalyst Bar

- HTML MUST meet WCAG 2.2 Levels A and AA.
- A PDF MUST be tagged and SHOULD conform to PDF/UA (ISO 14289).
- Text MUST be real text that can be selected, copied and read by software.
- Mathematics MUST follow the Mathematics rules below.
- Text MUST NOT be cut off when a reader doubles the text size alone.
- Pages MUST respect the reader's reduced-motion setting.
- Pages MUST be readable without a mouse, and SHOULD be readable without
  scripts.
- A PDF of 10 pages or more MUST have bookmarks.

### EPUB

- The pages inside an EPUB MUST meet the same bar as HTML.
- An EPUB SHOULD conform to EPUB Accessibility 1.1 at WCAG 2.2 Level AA.
- Its metadata MUST state the access modes, accessibility features and hazards,
  and SHOULD add a plain-language summary. The metadata MUST be true.
- An EPUB made from a paged source SHOULD keep that source's page numbers, with
  a page list, and MUST name the source if it does.

### Word

- Headings, lists and tables MUST use Word's own styles and structures, not text
  made to look like them.
- Every data table MUST mark its header row, and every picture that carries
  meaning MUST have alternative text.
- The document MUST name its language and have a title.

## Mathematics

- **MathML is what readers get.** In HTML and EPUB, every equation MUST be real
  MathML, with its fractions, roots, powers and matrices marked. LaTeX code
  placed inside MathML as text is not MathML.
- **LaTeX is what authors write.** Where an equation started as LaTeX, the source
  SHOULD be kept beside the MathML as an annotation, so it can be checked and
  reused.
- **PDF:** each equation MUST be tagged as a formula with a text alternative or
  attached MathML, and SHOULD have the MathML. A PDF made with LaTeX SHOULD be
  built with LaTeX's tagging turned on.
- **Word:** equations MUST be Word equations, not pictures or typed symbols.
- **Pictures of equations** MUST be converted, or declared as lost. A guess from
  OCR stays marked as unreviewed until a person accepts it.
- **What cannot be converted** MUST be declared, not left on the page as code.
- A person who reads the notation MUST check that the equations are right, by
  listening or in braille where possible.

## Conversion

These rules apply to any tool that opens a document in one format and writes it
in another, whatever the starting format.

- **Count what comes in.** A converter MUST record how many figures, figure
  descriptions, tables, table cells, headings, list items, equations and web
  links the source holds, and its language. Where the source cannot say, as with
  a scan, a person's count is used.
- **Use what is there.** If the source already has real text or structure, a
  converter MUST use it. OCR is for sources, or parts of them, that have neither.
- **Lose nothing silently.** Everything counted MUST come through as the matching
  structure in the output, or be declared as lost, with where and why.
- **Keep the words.** Without a translation, at least 95 percent of the source's
  words MUST come through.
- **Label the language it is in.** The output MUST name the language its text is
  written in, not the language planned for it.
- **Do not pass off guesses.** Text a tool writes, such as a drafted figure
  description or an uncertain OCR reading, MUST be marked as unreviewed until a
  person accepts it.
- **Count again, separately.** A converter SHOULD refuse to finish when something
  is lost and not declared. A separate check MUST compare the source and output,
  so that no tool grades its own work.
- **A declared loss is still a loss.** An output with one MUST NOT be called
  complete or accessible.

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

AEMS runs the automated checks. Its reporting plan says which formats and rules
are covered so far. A missing tool, an unreadable file or an empty
scan is `indeterminate`, never a pass. Every report MUST name each standard and
edition it checked, the criteria or clauses tested, what was not checked, and
the checks that still need a person.

## External Standards

| Standard | Use here |
|---|---|
| Revised Section 508, 36 CFR 1194 (2017 rule, E205.4) | Source of the floor |
| WCAG 2.0 (W3C, 2008) | The floor for HTML, PDF, EPUB and Word |
| WCAG 2.2 (W3C, 2023; ISO/IEC 40500:2025) | The higher bar for HTML |
| PDF/UA-1 (ISO 14289-1:2014) and PDF/UA-2 (ISO 14289-2:2024) | The higher bar for PDF |
| EPUB Accessibility 1.1 (W3C, 2024) | The higher bar for EPUB |
| MathML 3.0, 2nd edition (W3C, 2014; ISO/IEC 40314:2016) | The form of mathematics for readers |
| EN 301 549 V4.1.1 (2026-09) | European counterpart, watched for changes |
| Matterhorn Protocol 1.1 (PDF Association) | Splits PDF/UA-1 checks between software and people |

Links and status:
[External standards register](../references/external-standards-register.md).

The conversion rules are Catalyst's own and cite no outside standard.
These sources inform the rules. Naming them claims no conformance.

## Revision History

| Version | Status | Description |
|---|---|---|
| 0.1 | Proposed | 2026-12-23: accessible HTML and PDF, with a Section 508 floor and a higher Catalyst bar (ADR-0005). |
| 0.2 | Proposed | 2026-12-24: added EPUB, Word, conversion and mathematics rules. |
| 0.2.1 | Proposed | 2026-12-24: external standards give editions and link to the register. No requirement changed. |
