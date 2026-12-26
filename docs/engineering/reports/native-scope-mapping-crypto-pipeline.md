# Native scope mapping: crypto_pipeline to AES-SEC-001 and AES-SEC-002

Status: Assessment record, not a certification
Date: 2026-12-26
Prepared by: Claude for @dlworrell; no independent review asserted
Tracker: [AES #13](https://github.com/dlworrell/AES/issues/13), task 3

## Subject and standard revisions

| Item | Exact revision |
|---|---|
| Scope | `crypto_pipeline/` in dlworrell/code-noodling at `55a253f` (`main`) |
| AES-SEC-001 | `standards/AES-SEC-001-secure-c-cpp-coding-rules.md`, last changed in `9ddb98b` |
| AES-SEC-002 | `standards/AES-SEC-002-cross-language-secret-storage-boundaries.md`, last changed in `bb6bd33` |
| AEMS scanner | `scripts/aes_sec_001_scan.py` at `b37d31c32064151c953df12f7434a963f909230a` |

The scope is experimental C11 arithmetic with Python test tools. Its README says
that its arithmetic must not process keys or other secrets.

Paths below are inside the scope unless they say otherwise.

## AES-SEC-001: applicable

| Requirement | Result | Evidence |
|---|---|---|
| Local profile, waiver log and review ledger in the scope | Met | `docs/engineering/SECURE-C-CXX.md`, `AES-SEC-001-waivers.md`, `AES-SEC-001-review-dispositions.json` |
| The profile states every listed item | **Gap** | It lists sources, unsafe-code rules and waivers. It does not state the C standard, the required warnings, the sanitizers or the analyzer. They are only in `makefile` and `ci/` |
| Banned interfaces | Met | AEMS strict scan of the scope: 0 banned findings in 36 native files |
| Dangerous primitives reviewed | Met | 19 findings, 19 reviewed, 0 unresolved, no waivers |
| Explicit lengths and size checks | Met for the reviewed calls | Counts are limited to 1 to 1024 limbs. `CRYPTO-MEMORY-REVIEW.md` gives a bound for each call. The headers state that a short caller buffer cannot be detected |
| Parsers have fuzz harnesses (SHOULD) | Met for the certificate checkers | `tests/fuzz_certificates.c`, `ci/fuzz.sh` |
| AddressSanitizer and UndefinedBehaviorSanitizer (SHOULD) | Met | `makefile` sanitize targets, with recovery off |
| Static analysis | Met | `ci/validate.sh` runs clang-tidy |
| Warning baseline (SHOULD) | **Gap** | Builds use `-Wall -Wextra`. The baseline also names `-Wpedantic`, `-Wconversion`, `-Wsign-conversion`, `-Wshadow` and others, and no reason for leaving them out is recorded |
| C++ rules | Not applicable | The scope has no C++ |

## AES-SEC-002: applicable in part

The standard covers a repository that crosses a memory-safe/native boundary,
manages secrets **or** stores confidential state. The scope does the first:
Python loads `libcryptomult.so` through `ctypes`.

| Section | Result | Evidence or reason |
|---|---|---|
| ABI and ownership: production calls go through one small bridge | Met | `linking_ctypes.py` is the bridge. The benchmark and six test files also load the library directly, which the rule on production calls doesn't cover |
| ABI: pointer contracts | **Partly met** | `crypto_multiplier.h` states count, overlap and capacity rules. Lifetime and thread-affinity are not stated |
| ABI: heap ownership and callbacks | Not applicable | The bridge passes arrays that the caller owns, and uses no callback |
| Required local profile | **Gap** | The scope's profile does not mention the Python boundary |
| C and C++ boundary | As for AES-SEC-001 | See above |
| Swift boundary | Not applicable | No Swift |
| Secret and key lifecycle | Not applicable while the scope handles no secrets | The README forbids secrets. It says that erasure and the randomness source are not assessed |
| Encrypted storage | Not applicable | The scope stores no confidential state |
| Platform hardening | Not applicable now | Nothing is released as a production executable |
| Analysis and dynamic verification | Met where it applies | Sanitizers, fuzzing and clang-tidy, as above |

## Result

AES-SEC-002 can be declared `applicable` for this scope, limited to the ABI
sections. That would settle the `undecided` value for code-noodling in the
[Catylist inventory](https://github.com/dlworrell/Catylist/blob/dev-daily/inventory/repositories.json).
Declaring it is the owner's decision.

Work for code-noodling, not for AES:

1. State the C standard, warnings, sanitizers, analyzer and Python boundary in the
   scope's profile.
2. Adopt the missing warnings, or record why not.
3. State lifetime and thread rules for the pointer parameters that Python uses.

## Not checked

- The hosted runs were not repeated. Tool results are from the files at `55a253f`
  and one local AEMS scan.
- Python code in the scope was read only where it uses `ctypes`.
- Any later use with secret values makes the secret-lifecycle section apply and
  needs a new assessment.

## Reproduce

From a checkout of code-noodling at `55a253f`, with a checkout of AEMS at
`b37d31c32064151c953df12f7434a963f909230a` next to it. A later scanner can have
other rules and give other counts:

```sh
git -C ../AEMS checkout b37d31c32064151c953df12f7434a963f909230a
python3 ../AEMS/scripts/aes_sec_001_scan.py crypto_pipeline \
  --repo-name dlworrell/code-noodling --include-dangerous-primitives \
  --strict --strict-review-ratchet --format markdown
```
