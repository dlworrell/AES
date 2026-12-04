# ADR-0003: AES-SEC-003 Repository Security Verification

## Status

Accepted (adopted through Catylist ADR-0018, 2026-12-03)

Date: 2026-12-03
Decision authority: Donovan Worrell
AI-assisted drafting: Claude; no independent review asserted (Catylist ADR-0007 §2.6).
Numbering: ADR-0002 is reserved for the file identity, licensing and
documentation standard named in Catylist ADR-0007, so this record takes 0003.

## Context

AES-SEC-001 covers C and C++ code and AES-SEC-002 covers safe/native,
secret-storage and encrypted-storage boundaries. No AES standard yet covers
three language-independent risks:

- secrets, weak credentials and sensitive files entering a commit;
- CI workflows that expose a privileged token or a shell to untrusted input; and
- parsers outside C and C++ that read hostile input.

Catylist Code Law 5 forbids committing secrets. Catylist ADR-0004 and ADR-0009
forbid `pull_request_target` for untrusted code. Today both are enforced only by
GitHub secret scanning and review.

code-noodling piloted SecLists-based checks for these risks in report-only
mode (code-noodling ADR-0001, pull request #322). The first run found six real
input-handling defects, all of which were fixed.

## Decision

1. Add AES-SEC-003, "Repository Secret Hygiene, CI Workflow Security, and
   Hostile-Input Verification", as a standard with three parts: commit
   and repository hygiene, CI workflow security, and hostile-input
   verification.
2. Name an established, pinned, digest-verified reference corpus, initially
   SecLists, rather than a Catalyst-specific list (Catylist ADR-0007 §2.4).
3. Evaluate it in reporting mode until a repository's transition to
   enforcement is approved. AEMS implements the detectors (AEMS-ADR-003).
   Promotion to blocking follows the standard's AEMS enforcement direction and
   needs the owner's approval for each repository.

## Rationale

The rules are language-independent and repository-wide, so they belong in a
separate standard instead of inside AES-SEC-001 (C and C++) or AES-SEC-002
(language boundaries). The pilot shows the hostile-input part finds real
defects that hand-picked tests missed. It also shows the commit and workflow
parts can run on every pull request without blocking.

## Consequences

- AES gains one security standard. `aes-manifest.yaml` lists it as
  `adopted` (Catylist ADR-0018), and it is not a required profile.
- AEMS can publish shared reporting detectors against it.
- Each repository's first-run findings become evidence for the decision to
  move that repository to enforcement. The first run already reports an
  unpinned reusable workflow reference (`@main`) in both AES and Catylist.
- The standard is adopted. Blocking enforcement is the only future decision,
  made per repository with the owner's approval.

## Revision History

- 2026-12-03: Proposed.
- 2026-12-03: Catylist ADR-0018 retires the Draft status; AES-SEC-003 is
  adopted and stays in reporting mode until each repository's transition.
- 2026-12-03: Accepted. Status and Consequences now match the adoption;
  only blocking enforcement remains a future decision (AES issue #27).
