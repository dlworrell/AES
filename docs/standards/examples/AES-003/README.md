# AES-003 manifest examples

Informative. Each folder holds the manifest of a repository that does not exist.

| Example | What is wrong | Project Zero stops at | AEMS finding |
|---|---|---|---|
| [`valid-minimal`](valid-minimal/aes-manifest.yaml) | Nothing. It has every required field and no optional one | `CERTIFICATION`, because nobody has certified it | None before `CERTIFICATION` |
| [`invalid-missing-owner`](invalid-missing-owner/aes-manifest.yaml) | No `repository.owner` | `METADATA` | `AEMS-P0-METADATA-REPOSITORY-OWNER` |
| [`invalid-unknown-state`](invalid-unknown-state/aes-manifest.yaml) | `project_zero.state` is not an AES-002 state | `VALIDATION` | `AEMS-P0-VALIDATION-VALID-PROJECT-ZERO-STATE` |
| [`invalid-evidence-path`](invalid-evidence-path/aes-manifest.yaml) | `evidence.output_root` leaves the repository | `VALIDATION` | `AEMS-P0-VALIDATION-SAFE-EVIDENCE-OUTPUT` |

Every example also reports that certification is not approved and has no record.

Checked on 2026-12-26 with AEMS
[`bac3318`](https://github.com/dlworrell/AEMS/commit/bac331828b7756ff573024ee077c648aca86c561).
To repeat it, copy one folder into an empty Git repository, commit it, and run
`scripts/aems_project_zero.py` from AEMS on that repository. The finding names
belong to AEMS and may change there.
