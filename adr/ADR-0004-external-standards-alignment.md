# ADR-0004: Alignment With External Standards

## Status

Accepted, by the owner's merge of the pull request that adds this record.

Date: 2026-12-23
Decision authority: Donovan Worrell
AI-assisted drafting: Claude; no independent review asserted (Catylist ADR-0007 §2.6).
Authority: Catylist ADR-002 (AES owns engineering standards)

## Context

AES cites few standards from outside bodies, and unevenly. AES-001 and AES-002
name ISO 9001, ISO/IEC/IEEE 12207 and ISO/IEC/IEEE 15288 without an edition or
a link; two of those three were replaced in 2026. AES-SEC-001 names SEI CERT
and CWE without links. AES-DEV-001 cites nothing. Hardware and numerical work
has no reference to the IEEE standards it depends on.

The owner wants AES to embrace more established standards from IEEE and other
bodies, and confirmed that umbrella ADRs stay in Catylist and engineering ADRs
stay in AES.

## Decision

1. **AES keeps one register,** `references/external-standards-register.md`,
   of the external standards it uses. Each entry gives the edition, what it
   supports, how it is used and whether it is free to read.
2. **Look outside first.** A new or revised AES standard names the external
   standards that cover the same ground. If none is used, it says so and why.
3. **A listing creates no obligation.** Only the text of an AES standard binds a
   repository. An external requirement becomes binding when an AES standard
   states it in its own words, with its evidence, through the normal AES
   process. AEMS enforces AES requirements, not the register.
4. **No unearned claims.** No repository says it conforms to, complies with or
   is certified against an external standard without an assessment on record.
   "Informed by" and "aligned with" are used only where the register shows how.
5. **Name the edition.** Citations give the edition. Withdrawn, inactive and
   draft standards are not cited as current.
6. **Respect copyright.** Text from paid standards is not copied into any
   repository. AES cites the standard and clause and states its own rule.
7. **Conflicts.** Where an external standard and an AES rule differ, the AES
   rule applies inside Catalyst, and the difference is recorded in the AES
   standard with its reason.

## Rationale

Established standards carry experience one project cannot gather, and give
outside readers a familiar reference. A single register keeps editions current
in one place. Keeping it separate from obligations avoids importing hundreds of
requirements that nobody has reviewed, or claiming conformance that has not
been shown.

## Alternatives Considered

- **Adopt external standards in full.** Rejected. They are written for many
  kinds of organisation, several are paid, and none has been assessed here.
- **Cite standards in each AES document only.** Rejected. Editions drift apart,
  as they already have.
- **Keep the register in Catylist.** Rejected. It is an engineering matter, and
  Catylist ADR-002 gives those to AES.

## Consequences

- AES standards link to the register, and their references gain editions.
- The register needs a yearly check.
- Entries marked Candidate form a list of possible AES improvements. Each needs
  its own change.
- No repository's obligations change, and no AEMS check changes.

## Related Documents

- Related standards: AES-001, AES-002, AES-DEV-001, AES-BLD-001, AES-SEC-001
  and AES-SEC-003
- [External standards register](../references/external-standards-register.md)
- [CAN-004, Intellectual Lineage](../references/CAN-004-intellectual-lineage.md)

## Revision History

- 2026-12-23: Accepted by the owner's merge of the pull request that adds it.
