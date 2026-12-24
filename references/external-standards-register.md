# External Standards Register

Status: Adopted
Owner: AES
Authority: [ADR-0004](../adr/ADR-0004-external-standards-alignment.md)
Last checked: 2026-12-23

## Purpose

This register lists the standards from IEEE, ISO, IEC, NIST and other bodies
that inform AES, with the edition AES refers to and the AES standard each one
supports. ADR-0004 sets the rules for using it.

**A listing is not a claim of conformance.** Nothing in Catalyst has been
assessed or certified against any standard here.

## How to read the tables

**Use** has three values:

- **Reference:** AES draws on it. It creates no obligation.
- **Technical basis:** code or hardware in a repository is written to it, so
  it decides what correct behaviour is, in the edition that repository names.
- **Candidate:** worth adopting parts of. An AES change is needed first.

**Access** is *free* when the publisher offers the text at no charge, and
*paid* when it has to be bought.

## Engineering process

| Standard | Covers | Supports | Use | Access |
|---|---|---|---|---|
| [ISO/IEC/IEEE 12207:2026](https://www.iso.org/standard/90219.html) | Software life cycle processes | AES-001, AES-002, AES-DEV-001 | Reference | Paid |
| [ISO/IEC/IEEE 15288:2023](https://www.iso.org/standard/81702.html) | System life cycle processes, including hardware | AES-001, AES-002 | Reference | Paid |
| [ISO/IEC/IEEE 42010:2022](https://www.iso.org/standard/74393.html) | Architecture descriptions, including recording decisions and their rationale | ADR practice in AES-DEV-001 | Reference | Paid |
| [ISO/IEC/IEEE 29148:2018](https://www.iso.org/standard/72089.html) | Requirements engineering. A third edition is in draft. | Requirement wording and traceability | Candidate | Paid |
| [IEEE 1012-2024](https://store.accuristech.com/standards/ieee-1012-2024?product_id=2904795) | Verification and validation of systems, software and hardware, by integrity level | Evidence rules in AES-DEV-001; the AEMS fitment review | Candidate | Paid |
| [ISO/IEC/IEEE 29119-1:2022](https://www.iso.org/standard/81291.html), with parts 2, 3 and 4 (2021) | Software testing: concepts, processes, documentation and techniques | Test evidence in AES-DEV-001 and AES-BLD-001 | Candidate | Paid |
| [ISO 9001:2026](https://www.iso.org/quality-management/iso-9001-2026) | Quality management systems | AES-001, AES-002 | Reference | Paid |

## Languages, platforms and arithmetic

| Standard | Covers | Supports | Use | Access |
|---|---|---|---|---|
| ISO/IEC 9899, C. Current edition: 9899:2024 (C23) | The C language | AES-SEC-001, AES-BLD-001; C in atarix, evo, code-noodling and openCUDA. Several projects target C11 or C17. | Technical basis | Paid |
| [IEEE Std 1003.1-2024](https://standards.ieee.org/standard/1003_1-2024.html), POSIX.1 (Issue 8), also ISO/IEC/IEEE 9945:2026 | Operating system interface, shell and utilities | AES-BLD-001; shell and system code | Technical basis | [Free online](https://pubs.opengroup.org/onlinepubs/9799919799/) |
| [IEEE 754-2019](https://standards.ieee.org/ieee/754/6210/) | Floating-point arithmetic | Numerical results in openCUDA, evo and code-noodling | Technical basis | Paid |
| [IEEE 1800-2023](https://doi.org/10.1109/ieeestd.2024.10458102), SystemVerilog, which includes Verilog | Hardware description and verification language | RTL in atarix | Technical basis | [Free through IEEE GET](https://ieeexplore.ieee.org/browse/standards/get-program/page/series?id=80) |

## Security

| Standard | Covers | Supports | Use | Access |
|---|---|---|---|---|
| [NIST SP 800-218](https://csrc.nist.gov/pubs/sp/800/218/final), SSDF 1.1 | Secure software development practices. Version 1.2 is a draft and is not used. | AES-SEC-001, AES-SEC-003, AES-DEV-001 | Candidate | Free |
| [SLSA 1.2](https://slsa.dev/spec/v1.2/) | Supply chain integrity: Build and Source tracks | AES-BLD-001; signed commits and releases | Candidate | Free |
| [SEI CERT coding standards](https://wiki.sei.cmu.edu/confluence/display/seccode/SEI+CERT+Coding+Standards) | Secure C and C++ | AES-SEC-001 | Reference | Free |
| [MISRA C:2025](https://misra.org.uk/product-category/misra-c-2/) | C in critical systems | AES-SEC-001; firmware and safety-related C | Candidate | Paid |
| [CWE Top 25, 2026](https://cwe.mitre.org/news/) | The most dangerous software weaknesses | AES-SEC-001, AES-SEC-003 | Reference | Free |
| [OWASP ASVS 5.0](https://github.com/OWASP/ASVS) | Verifying web application security | Web code, such as Just-a-Geek-LLC | Candidate | Free |
| [NIST SP 800-63B-4](https://pages.nist.gov/800-63-4/sp800-63b.html) | Authentication | Catylist ADR-0020 and ADR-0021 | Reference | Free |

## Documents and accessibility

| Standard | Covers | Supports | Use | Access |
|---|---|---|---|---|
| [WCAG 2.2](https://www.w3.org/TR/WCAG22/), also ISO/IEC 40500:2025 | Web accessibility | Web pages; the Just-a-Geek-LLC site already aims for AA contrast | Candidate | Free |
| [RFC 2119](https://www.rfc-editor.org/rfc/rfc2119) with [RFC 8174](https://www.rfc-editor.org/rfc/rfc8174) | The meaning of MUST, SHOULD and MAY | Requirement levels in every AES standard | Reference | Free |

## Standards not to cite as current

| Standard | Why | Instead |
|---|---|---|
| IEEE 828-2012, configuration management | Inactive since 2023-03-30. A revision is in progress. | ISO/IEC/IEEE 12207:2026 |
| ISO/IEC/IEEE 12207:2017 | Withdrawn and replaced in 2026 | ISO/IEC/IEEE 12207:2026 |
| ISO 9001:2015 | Withdrawn and replaced in September 2026 | ISO 9001:2026 |
| IEEE 1364, Verilog | Merged into IEEE 1800 | IEEE 1800-2023 |

## Upkeep

- Check every entry at least once a year, and whenever a standard here is cited
  in a new ADR. Update **Last checked** only after checking them all.
- Editions were confirmed from publisher pages where one was available. For
  IEEE 1012 the source is a standards reseller, and for ISO/IEC 9899 and the
  dates of 29119 parts 2 to 4 it is secondary sources.
- Paid standards have not been read for this register. Their entries rest on
  the published scope and abstract. Buy and read the text before adopting any
  requirement from one.

## Revision History

- 2026-12-23: Created under ADR-0004.
