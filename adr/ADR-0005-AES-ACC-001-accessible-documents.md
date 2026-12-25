# ADR-0005: A Standard for Accessible Documents and Conversions

## Status

Accepted, by the owner's merge of the pull request that adds this record.

This accepts AES-ACC-001 as a **proposed** standard with report-only checks.
Adopting it for every governed repository is a separate Catylist decision.

Date: 2026-12-23
Decision authority: Donovan Worrell
AI-assisted drafting: Claude; no independent review asserted (Catylist ADR-0007 §2.6).
Authority: Catylist ADR-002 (AES owns engineering standards)
Numbering: ADR-0002 is reserved, and ADR-0004 is in review.

## Context

The projects publish web pages and PDF papers. No AES standard says what makes
them accessible, and no shared check exists. The owner asked for a test that
applies Section 508 in full and reaches as far as it can toward his own
accessibility principles (model framework, version 1.0, 2026-12-21).

The owner's `engineering-docs-toolkit` exists to make documents accessible
wherever they start. It was written without a shared specification. A trial on
its pilot output showed that a conversion can look clean only because its
figures, tables and headings are gone.

Section 508 still points to WCAG 2.0, published in 2008. Meeting it leaves out
later work on phones, low vision and touch, and PDF/UA.

## Decision

1. Add [AES-ACC-001](../standards/AES-ACC-001-accessible-html-and-pdf-documents.md).
2. Use two levels: a Section 508 floor, and a higher Catalyst bar built on
   WCAG 2.2, PDF/UA and the owner's principles.
3. Judge the published file itself. An accessible copy does not excuse it.
4. Require people to check what software cannot, and forbid claims of
   accessibility from automated results alone.
5. Make every waiver temporary.
6. Cover EPUB and Word as well as HTML and PDF.
7. Add a conversion rule: nothing is lost silently. The converter counts and
   declares, and AEMS counts again separately.
8. Give readers MathML and keep LaTeX as the author's source. LaTeX code shown
   as text does not count as accessible mathematics.
9. Leave the scanners to AEMS and start in report-only mode.

## Alternatives Considered

- **Section 508 alone.** Rejected. It is the owner's floor, not his goal.
- **WCAG 2.2 alone.** Rejected. It would hide which failures break the 508
  floor, and it says little about PDF structure.
- **Require full PDF/UA now.** Rejected for now. The current checks cover only
  part of it, so the standard says SHOULD.
- **Check only the output of a conversion.** Rejected. It cannot see what is
  missing.

## Consequences

- Published files gain one shared definition and shared checks.
- `engineering-docs-toolkit` gains a specification to build to. Its reader for
  each format fills the same document model, so the conversion rule applies to
  all of them.
- Authors spend time on tags, text alternatives and testing with people.
- No repository is blocked until the standard is adopted and the owner approves
  enforcement there.

## Revision History

- 2026-12-23: Accepted by the owner's merge of the pull request that adds it.
