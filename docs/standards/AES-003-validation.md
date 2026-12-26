# AES-003 Supporting Document: Manifest Validation Requirements

Status: Adopted
Owner: AES
Parent: AES-003 Repository Manifest Standard

## Purpose

Define validation expectations for Catalyst repository manifests.

## Validation Requirements

A repository manifest should be validated for:

- file presence
- parseability
- manifest version
- repository identity
- repository ownership
- lifecycle state
- Project Zero state
- applicable standards
- dependency references
- evidence references
- standard applicability entries, including a reason for every not-applicable entry
- governed project scopes, when declared
- licensing decisions, when declared

## Governed Project Scope Validation

When a manifest declares `scopes`, validation should report:

- duplicate scope identifiers or paths;
- scope paths that are not top-level directories, do not exist, or are nested in another scope;
- missing required scope fields;
- a scope class broader in authority than the repository's primary class;
- not-applicable standard entries without a reason;
- scope evidence paths outside `<scope>/docs/engineering/`;
- dependencies on undeclared scopes, and dependency cycles;
- governed files claimed by more than one scope.

A manifest without `scopes` is validated exactly as before.

## Licensing Decision Validation (proposed)

When a manifest declares `licensing`, validation should report:

- a missing `default` entry, or an entry missing `rights_holder`, `copyright`, or `license`;
- license values that are not valid SPDX license expressions;
- `LicenseRef-` identifiers without a matching `LICENSES/<identifier>.txt`;
- override paths that are absolute, escape the repository root, do not exist, or are duplicated;
- disagreement with the repository's REUSE annotations, when REUSE has been adopted.

Until AES adopts this declaration from pilot evidence, these results are report-only (Catylist ADR-0007 §2.5).

## Field Validation

Validation should report:

- each required field that is missing, by its key;
- a `manifest_version` whose major version is not supported;
- a Project Zero state that AES-002 does not define;
- a declared Project Zero state later than the evidence supports;
- any path in the manifest that is absolute or contains `..`, including `evidence.output_root`;
- a path to existing evidence that does not exist, such as `project_zero.certification.evidence` or a standard's `evidence` entry. `evidence.output_root` is where evidence will be written, so it need not exist;
- an accepted deferral without an `id`, `requirement`, `rationale`, `owner` or `intended_resolution`;
- a class or inventory revision that differs from the Catylist inventory, when the manifest gives them.

The [examples](examples/AES-003/README.md) show expected results.

## Validation Results

Validation should produce a repeatable result that can be preserved as engineering evidence.

AEMS should report missing, malformed, stale, or contradictory manifest data.

## Compatibility

Manifest changes should preserve compatibility where practical.

Breaking manifest changes should require a new manifest version and migration guidance.
