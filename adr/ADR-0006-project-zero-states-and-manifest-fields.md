# ADR-0006: Project Zero States and Manifest Fields

## Status

Accepted, by the owner's merge of the pull request that adds this record.

Date: 2026-12-26
Decision authority: Donovan Worrell
AI-assisted drafting: Claude; no independent review asserted (Catylist ADR-0007 §2.6).
Authority: Catylist ADR-002 (AES owns engineering standards)
Issues: [#2](https://github.com/dlworrell/AES/issues/2),
[#3](https://github.com/dlworrell/AES/issues/3)

## Context

AES-002 describes a Project Zero workflow but not the states a repository
passes through. AES-003 names the manifest's fields in words but not their keys.
AEMS had to choose both, so its code was the only place they were written down.
Catylist also wants each manifest to point back to its inventory entry
([Catylist #18](https://github.com/dlworrell/Catylist/issues/18)), and AES-003
had left that field undefined.

## Decision

1. **AES-002 owns the eight Project Zero states,** with the evidence and the exit
   rule for each. They are the states AEMS already reports.
2. **AES-003 owns the manifest keys.** The table below settles each field.
3. **One manifest, at the repository root.** `aes-manifest.yaml` is the standard
   name. `.aems/` holds AEMS tool settings, not a second manifest. Readers may
   still accept `.aems/manifest.yaml`, `.yml` or `.json` from repositories that
   have no root manifest.
4. **The manifest points back to Catylist** with `repository.class`,
   `governance.authority_repository` and `governance.inventory_revision`.

| Field asked for | Decision | Key |
|---|---|---|
| Manifest version | Required | `manifest_version` |
| Identity, name, owner, role | Required | `repository.id`, `.name`, `.owner`, `.role` |
| Lifecycle state | Required | `repository.lifecycle` |
| Primary branch, issue tracker | Required | `repository.primary_branch`, `.issue_tracker` |
| Project Zero state | Required | `project_zero.state` |
| Applicable standards | Required | `standards.applicable` |
| Ownership and documentation authority | Required to finish classification | `repository.ownership`, `documentation.authority` |
| Enabled capabilities | Optional | `automation.enabled_modules` |
| Evidence output location | Optional | `evidence.output_root` |
| Template version | Optional | `automation.template_revision` |
| Governance authority and class | Optional until Catylist #18 is done | `governance.authority_repository`, `repository.class` |
| Inventory revision | Optional until Catylist #18 is done | `governance.inventory_revision` |
| AES version | Not one value. Each standard may give its own `revision` in the entry form | `standards` entry |
| AEMS version | Not adopted. The workflow that calls AEMS already pins it, and a second copy would drift | none |

## Alternatives Considered

- **A set of manifest files under `.aems/`,** as #3 first proposed. Rejected:
  the root file is adopted, and splitting it adds places to disagree.
- **A Catylist commit SHA as the inventory revision.** Rejected: every Catylist
  commit would make every manifest look out of date. The value is the revision
  the inventory itself declares.
- **Leaving the states in AEMS.** Rejected: AEMS may not define AES obligations.

## Consequences

- No AEMS check changes and no repository is newly blocked. Adopted does not mean
  enforced (Catylist ADR-0018, decision 4).
- AEMS does not yet do three things these standards now describe: refuse an
  unsupported major `manifest_version`, report a declared state later than the
  evidence supports, and let an accepted deferral clear its requirement. Each
  is AEMS work of its own.
- Existing manifests that use an accepted older key stay valid.
- Some repositories have no manifest, or one without every required field. Their
  remediation is tracked in
  [Catylist #27](https://github.com/dlworrell/Catylist/issues/27).
- Catylist must add a revision to its inventory before
  `governance.inventory_revision` can be checked.

## Related Documents

- [AES-002](../docs/standards/AES-002-project-zero-standard.md)
- [AES-003](../docs/standards/AES-003-repository-manifest-standard.md)
- [Manifest fields](../docs/standards/AES-003-manifest-fields.md)

## Revision History

- 2026-12-26: Accepted by the owner's merge of the pull request that adds it.
