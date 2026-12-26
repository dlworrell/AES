# AES-003 Supporting Document: Manifest Field Requirements

Status: Adopted
Owner: AES
Parent: AES-003 Repository Manifest Standard

## Purpose

Define the initial field set expected in a Catalyst repository manifest.

## Core Fields

A governed repository's manifest shall provide these fields. The older keys stay
valid. New manifests should use the first key.

| Field | Key | Older keys also accepted |
|---|---|---|
| Manifest version | `manifest_version` | `schema_version` |
| Repository identifier | `repository.id` | `repository.identifier`, `repository.full_name` |
| Repository name | `repository.name` | |
| Repository owner | `repository.owner` | `owner` |
| Repository role | `repository.role` | |
| Lifecycle state (AES-001) | `repository.lifecycle` | `lifecycle.state` |
| Project Zero state (AES-002) | `project_zero.state` | `repository.project_zero_state` |
| Applicable AES standards | `standards.applicable` | `applicable_standards` |
| Primary branch | `repository.primary_branch` | `repository.default_branch`, `primary_branch` |
| Issue tracker | `repository.issue_tracker` | `links.issues`, `issue_tracker` |

To leave the `CLASSIFICATION` state of AES-002, a manifest shall also provide:

| Field | Key | Older keys also accepted |
|---|---|---|
| Ownership class | `repository.ownership` | `classification.ownership` |
| Documentation authority | `documentation.authority` | `repository.documentation_authority`, `authority.documentation` |

These fields provide the minimum information needed for repository discovery, lifecycle reporting, and AEMS inspection.

## Certification Fields

| Key | Required | Meaning |
|---|---|---|
| `project_zero.certification.status` | to leave `CERTIFICATION` | `approved` once the owner has approved the record. Any other value means not approved |
| `project_zero.certification.evidence` | to leave `CERTIFICATION` | Path of the certification record, relative to the repository root |
| `project_zero.accepted_deferrals` | no | List of deferrals. Each has `id`, `requirement`, `rationale`, `owner` and `intended_resolution` |

## Capability and Evidence Fields

These fields are optional.

| Key | Meaning |
|---|---|
| `automation.enabled_modules` | Capabilities the repository asks AEMS to run. AEMS publishes the names it supports |
| `automation.template_revision` | The `repo_templates` revision the repository was created from |
| `evidence.output_root` | Where generated evidence goes, relative to the repository root, without `..` |
| `evidence.formats` | Evidence formats to keep, for example `json` and `markdown` |

## Governance Back-Pointer

These fields tie a manifest to its entry in the Catylist inventory
(`inventory/repositories.json`). They are optional until
[Catylist #18](https://github.com/dlworrell/Catylist/issues/18) is done.

| Key | Meaning |
|---|---|
| `governance.authority_repository` | The governing repository, `dlworrell/Catylist` |
| `repository.class` | The class the inventory gives this repository |
| `governance.inventory_revision` | The revision the inventory declared when this manifest was last checked against it. It is not a commit SHA |

If the manifest and the inventory disagree, the inventory wins and the
disagreement is reported.

## Supplemental Fields

A repository may also provide fields for:

- contacts
- labels
- dashboards
- release policy
- certification history
- related repositories
- documentation roots
- generated reports
- accepted deferrals

Supplemental fields should not contradict core repository identity, lifecycle, ownership, or standards information.

## Standard Applicability Entry

A manifest that lists the standards governing a repository or a governed project scope uses the following entry form for each standard:

| Field | Required | Meaning |
|---|---|---|
| `id` | yes | The standard identifier, for example `AES-SEC-001` |
| `applicability` | yes | `applicable` or `not-applicable` |
| `reason` | when `not-applicable` | Why the standard does not apply, for example the absence of a C or C++ surface |
| `revision` | no | The version of the standard the repository adopted |
| `evidence` | no | Map of adoption-evidence paths relative to the repository root, for example `profile`, `waiver_log`, and `review_dispositions` |

A not-applicable entry without a `reason` is invalid. Omitting a governing standard is not a substitute for a not-applicable entry.

## Governed Project Scopes

`scopes` is an optional top-level list. It is defined by AES-003 under Catylist `docs/adr/ADR-0004-governed-project-scopes.md`. A manifest without `scopes` is unchanged.

Each scope entry provides:

| Field | Required | Meaning |
|---|---|---|
| `id` | yes | Stable scope identifier, unique within the manifest |
| `path` | yes | The top-level directory the scope owns, with a trailing `/` |
| `owner` | yes | The accountable owner of the scope |
| `class` | yes | The scope's primary class, from the same vocabulary as the repository's primary class, and no broader in authority than it |
| `lifecycle` | yes | The scope's lifecycle state, from the same vocabulary as the repository's lifecycle state |
| `standards` | yes | Standard applicability entries for the scope; evidence paths must be under `<path>docs/engineering/` |
| `dependencies` | no | Declared dependencies on other scopes; omitted or empty means none |

Each dependency entry provides:

| Field | Required | Meaning |
|---|---|---|
| `scope` | yes | The `id` of the scope depended on |
| `kind` | yes | The kind of dependency, for example `data`, `build`, or `runtime` |
| `interface` | no | The documented interface of the other scope that the dependency uses |
| `description` | no | A short explanation of the dependency |

Example (informative):

```yaml
scopes:
  - id: native-core
    path: native-core/
    owner: dlworrell
    class: experimental
    lifecycle: active
    standards:
      - id: AES-SEC-001
        applicability: applicable
        evidence:
          profile: native-core/docs/engineering/SECURE-C-CXX.md
          waiver_log: native-core/docs/engineering/AES-SEC-001-waivers.md
          review_dispositions: native-core/docs/engineering/AES-SEC-001-review-dispositions.json
  - id: analysis-scripts
    path: analysis-scripts/
    owner: dlworrell
    class: experimental
    lifecycle: bootstrap
    standards:
      - id: AES-SEC-001
        applicability: not-applicable
        reason: Python-only scope with no C or C++ surface.
    dependencies:
      - scope: native-core
        kind: data
        interface: native-core/docs/output-format.md
        description: Reads the result files that native-core produces.
```


## Licensing Decisions (proposed)

`licensing` is an optional top-level mapping, proposed under Catylist `docs/adr/ADR-0007-governed-check-in-and-shared-automation.md`. A manifest without `licensing` is unchanged.

| Field | Required | Meaning |
|---|---|---|
| `default` | yes | The licensing entry for all content not matched by an override |
| `overrides` | no | Licensing entries for specific paths; omitted or empty means none |

Each licensing entry provides:

| Field | Required | Meaning |
|---|---|---|
| `path` | overrides only | A file, or a directory with a trailing `/`, relative to the repository root |
| `rights_holder` | yes | The person or organization holding the rights, for example `Donovan Worrell` or `King County Elections` |
| `copyright` | yes | The copyright text as it will appear in `SPDX-FileCopyrightText`, for example `2026 Donovan Worrell` |
| `license` | yes | An SPDX license expression, for example `Apache-2.0` or `LicenseRef-KingCounty-PublicData` |
| `third_party` | no | `true` when the rights holder is not the repository owner; defaults to `false` |
| `note` | no | A short explanation, for example the source of third-party data |

Example (informative):

```yaml
licensing:
  default:
    rights_holder: Donovan Worrell
    copyright: 2026 Donovan Worrell
    license: Apache-2.0
  overrides:
    - path: election-data/input/king-county/
      rights_holder: King County Elections
      copyright: King County Elections
      license: LicenseRef-KingCounty-PublicData
      third_party: true
      note: Public dataset published by King County Elections with no license stated.
    - path: reports/elections/
      rights_holder: Donovan Worrell
      copyright: 2026 Donovan Worrell
      license: CC-BY-4.0
```

A Catylist governance back-pointer is planned under dlworrell/Catylist#18 and is not defined here.
