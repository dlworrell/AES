# AES-SEC-003: Repository Secret Hygiene, CI Workflow Security, and Hostile-Input Verification

Status: Adopted
Version: 0.2
Owner: AES
Authority: Catylist Code of Conduct Laws 2, 5 and 6; Catylist ADR-0004, ADR-0007 and ADR-0009
Implemented by: AEMS (`docs/engineering/AES-SEC-003-reporting-plan.md`)
Scope: Catalyst project-owned repositories, their commits, their CI workflows,
and code that reads input it does not control

## Purpose

This standard defines three repository-level security obligations that apply
whatever language a project uses:

1. a change must not add a secret, a weak credential or a sensitive file;
2. CI workflows must not hand untrusted input a privileged token, an
   unreviewed action or a shell; and
3. code that reads input it does not control must be tested with an
   established hostile-input corpus and must fail closed.

It extends [AES-SEC-001](AES-SEC-001-secure-c-cpp-coding-rules.md) and
[AES-SEC-002](AES-SEC-002-cross-language-secret-storage-boundaries.md). It
supplies the detection rules for the AES-SEC-002 tracked-file gate and
generalizes the AES-SEC-001 parser-fuzzing rules to every language. It does
not replace either standard.

## Rule Levels

- MUST: violation blocks acceptance unless waived, once the repository's
  reporting baseline has been ratcheted and its transition to enforcement
  is approved.
- SHOULD: expected default; deviation requires a recorded engineering reason.
- MAY: permitted option.
- BANNED: prohibited outside an explicitly reviewed exception.

Until a repository's transition to enforcement is approved, every rule is
evaluated there in reporting mode only.

## Applicability

| Part | Applies to |
|---|---|
| Commit and repository hygiene | Every project-owned repository |
| CI workflow security | Every project-owned repository with GitHub Actions workflows |
| Hostile-input verification | Every governed scope that parses files, network responses, command-line arguments, environment values, pull-request content or other input it does not control |

External reference repositories are inventoried but are not subject to
project-owned policy. A repository records which parts apply, and why, in its
AEMS adoption inventory entry.

## Commit and Repository Hygiene

- Every pull request and every push to a protected integration branch MUST be
  scanned for the lines, paths and commit messages it adds.
- A repository MUST keep a passing tracked-tree baseline; a repository without
  a usable diff base MUST be scanned in full rather than skipped.
- The scan MUST detect at least:
  - high-confidence credential formats: private-key headers, cloud access
    keys, forge and chat tokens, AI-provider keys and JSON Web Tokens;
  - a secret-named identifier, from the reference corpus's secret keywords,
    assigned a high-entropy literal;
  - a password-named identifier assigned a value from the reference corpus's
    common-password list; and
  - an added path whose name is a known sensitive file (environment files, SSH
    keys, credential stores, VCS metadata, database dumps) or has a key-store
    extension.
- References and placeholders (`${{ secrets.X }}`, environment lookups,
  `<placeholder>`, masked values) MUST NOT be reported as secrets.
- Scan reports, logs and annotations MUST NOT contain a matched value. They
  MAY show a short prefix and the length (Catylist Code Law 5).
- A secret that has been committed MUST be treated as exposed and rotated.
  Removing it from history is a destructive migration governed by AES-SEC-002,
  not a lint fix.
- Test fixtures that need credential-shaped strings SHOULD assemble them at run
  time instead of committing complete tokens.

## CI Workflow Security

- Workflows that run pull-request code MUST NOT use `pull_request_target` or
  `workflow_run` (Catylist ADR-0004 rule 4, ADR-0009 decision 9). An exception
  needs an accepted Catylist decision for that workflow.
- Every remote action and reusable workflow MUST be pinned to a full 40-hex
  commit SHA. Tags, branches and short SHAs are BANNED. Local actions
  (`./...`) are exempt.
- Every workflow MUST declare top-level `permissions`. `write-all` is BANNED.
  Jobs SHOULD request only the scopes they use.
- Untrusted expression contexts MUST NOT be expanded directly inside a `run:`
  script. This covers pull-request titles, bodies and branch names; issue and
  comment text; commit messages; free-text `inputs`; and `github.head_ref`.
  Pass them through `env:` and quote them in the shell.
- A `boolean`, `choice` or `number` input SHOULD also go through `env:`; it is
  reported as an advisory, because GitHub validates its value.
- Downloading and executing a remote script without a digest check
  (`curl ... | sh`) is BANNED.
- `actions/checkout` SHOULD set `persist-credentials: false` unless the job
  pushes.
- A job reachable from `pull_request` SHOULD NOT reference repository secrets.
- These checks are regression signals, not a trust boundary: a pull request can
  edit its own workflows (Catylist ADR-0007 §2.3). Branch rulesets and trusted
  required checks remain the gate.

## Hostile-Input Verification

- Each governed scope in this part's applicability MUST list its trust
  boundaries: every place it reads input it does not control, and the
  component that parses it.
- Each listed boundary MUST be exercised by tests that feed it payloads from
  the reference corpus. Payloads are chosen by input kind: markup and XSS,
  path traversal, URL schemes, XML external entities, command injection and
  shell metacharacters, format strings, numeric edge values, and generally
  hostile strings.
- On hostile input, a boundary MUST fail closed with the scope's documented
  error. A crash, an unhandled exception, an abort, undefined behaviour or a
  silent acceptance of trailing data is a defect.
- Sizes, counts and lengths taken from input MUST be validated against
  documented limits before any allocation or loop that depends on them.
- Numeric parsers MUST reject non-finite values, overflow and trailing text
  unless the format defines them.
- URL and path allowlists MUST decide on the decoded, normalized form; encoded
  separators and traversal segments MUST be refused.
- Payload samples SHOULD be deterministic (seeded), so a failure reproduces
  with the same inputs.
- Hostile-input tests MAY fall back to a small built-in seed set when run
  offline. CI MUST treat a missing corpus as `indeterminate`, never `pass`.
- Hostile-input tests live in the scope's own tests and `ci/` (Catylist
  ADR-0004). They SHOULD NOT be part of the scope's required test results
  until the repository's transition to enforcement is approved.

## Reference Corpus

- The reference corpus MUST be an established, maintained resource (Catylist
  ADR-0007 §2.4). The initial corpus is
  [SecLists](https://github.com/danielmiessler/SecLists) (MIT License).
- The corpus MUST be pinned to one full commit, with a SHA-256 per file, and
  MUST be refused on any digest mismatch.
- The corpus SHOULD NOT be vendored into repositories. It is fetched at the
  pinned commit into an ignored cache.
- Changing the commit or the files used is a dependency change. It MUST be made
  in a reviewed pull request that refreshes every digest (Catylist Code Law 1).

## Outcomes

Every check MUST report exactly one of `pass`, `violation` or `indeterminate`
(Catylist ADR-0007 §2.3). Failure to fetch or verify the corpus, an unknown
diff base, an unreadable workflow and a malformed waiver file are all
`indeterminate`. Advisories are reported and never change the outcome.

## Evidence

An adopting repository MUST record:

- its AEMS adoption inventory entry: which parts apply and why;
- the AEMS commit and corpus commit used;
- the commit scan, tree baseline and workflow lint results;
- the list of trust boundaries and the tests that exercise each one;
- the defects found and their fixes or waivers; and
- for each scope still in reporting mode, the reason and the planned
  transition.

## AEMS Enforcement Direction

AEMS SHOULD ratchet this standard in reporting mode before blocking:

1. publish the pinned corpus, the commit scan and the workflow lint as a
   reusable, commit-pinned workflow;
2. inventory each repository's adoption and applicability;
3. report each repository's first run and baseline its gaps;
4. require trust-boundary lists and hostile-input tests for new boundaries;
5. block new commit-scan and workflow violations only after the repository's first-run findings are fixed or waived, and the
   owner approves its transition (Catylist ADR-0009 decision 8); and
6. add the check to the repository ruleset only at that point.

AEMS owns detector implementation. AES owns these obligations. Catylist owns
the authority relationship between them.

## Waivers

A waiver is required for every MUST or BANNED violation. It MUST name the rule,
the path (a pattern is allowed within one scope), the owner, the reason and an
expiry date. An expired or incomplete waiver is itself a violation (Catylist
Code Law 2). A waiver never covers another repository or scope (Catylist
ADR-0004 rule 6). A waiver never permits keeping a live credential in a
repository.

## Influences

- The code-noodling report-only pilot (code-noodling ADR-0001, pull request
  #322). Its first run found six defects in three scopes: aborts on oversized
  and non-numeric sizes, trailing-text acceptance, a non-finite vote count, a
  non-finite contest-order value, an unwrapped XML parse error, and encoded
  path traversal past a URL allowlist. All six were fixed.

## References

- [SecLists](https://github.com/danielmiessler/SecLists)
- [GitHub Actions security hardening](https://docs.github.com/actions/security-for-github-actions/security-guides/security-hardening-for-github-actions)
- [OWASP Web Security Testing Guide](https://owasp.org/www-project-web-security-testing-guide/)
- MITRE CWE-20 (improper input validation), CWE-22 (path traversal), CWE-78
  (OS command injection) and CWE-798 (hard-coded credentials)
- NIST SP 800-218 (SSDF 1.1), SLSA 1.2 and OWASP ASVS 5.0: see the
  [external standards register](../references/external-standards-register.md)

## Related Documents

- Catylist `CODE_OF_CONDUCT.md` Laws 1, 2, 5 and 6
- Catylist `docs/adr/ADR-0004-governed-project-scopes.md`
- Catylist `docs/adr/ADR-0007-governed-check-in-and-shared-automation.md`
- Catylist `docs/adr/ADR-0009-codeql-assisted-security-review.md`
- [ADR-0003](../adr/ADR-0003-AES-SEC-003-Repository-Security-Verification.md)
- AEMS `docs/adr/AEMS-ADR-003-seclists-reference-corpus.md`

## Review Cadence

This standard SHOULD be reviewed when the reference corpus commit changes, when
GitHub Actions changes its trigger or token model, when a new credential format
becomes common in the ecosystem, or when a repository's first run finds a class
of defect that these rules do not name.

## Revision History

- 0.1 (2026-12-03): Initial draft from the code-noodling pilot. Reporting mode
  only.
- 0.2 (2026-12-03): Adopted (Catylist ADR-0018). Reporting mode continues
  until each repository's transition to enforcement is approved.
- 2026-12-23: Added external standards references (ADR-0004). No requirement
  changed.
