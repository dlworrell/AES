# Naming and Lineage Notes

Status: Adopted

These entries follow [CAN-004](CAN-004-intellectual-lineage.md). An influence is
evidence, not command: nothing here settles a design question or chooses a name.
Links were read on 2026-12-26.

## Names

### Atarix and AtariX

| | Atarix | AtariX |
|---|---|---|
| What it is | The operating-system project in `dlworrell/atarix`, part of Catalyst | An emulator that runs Atari ST and TT software on macOS |
| Author | Donovan Worrell | Andreas Kromke, as the successor to MagicMac X. Steve Bagley keeps a [separate copy](https://github.com/SteveBagley/AtariX) that aims at 64-bit macOS |
| Licence | See its repository | GPL-3.0 |
| Source | `dlworrell/atarix` | [gitlab.com/AndreasK/AtariX](https://gitlab.com/AndreasK/AtariX) |

The two names differ only in the case of one letter, and both concern Atari
computers, so readers and search engines will confuse them. The projects are not
related, and this record knows of no code shared between them.

- Write **Atarix** for this project, and never AtariX.
- Where confusion is likely, add "the Catalyst operating-system project".
- Whether to keep the name is undecided. It is already in the
  [Project Zero parking lot](../canon/000-Project-Zero.md#parking-lot) and is the
  owner's decision. No trademark search has been made.

### Catalyst and Catylist

**Catalyst** is the ecosystem. **Catylist** is the repository that governs it,
`dlworrell/Catylist`. The spelling is the repository's name, not a mistake to
correct. The final review of the Catalyst name is also in the parking lot.

## Influences

### The 65C816 XL OS

- **Source:** the [specification](https://drac030.krap.pl/en-specyfikacja.php) by
  KMK, known as DRAC030.
- **Idea:** a modified Atari XL/XE ROM that lets programs use the 65C816's native
  mode with interrupts enabled. It adds native interrupt vectors, a system call
  through the `COP` instruction, and a memory manager for memory above 64 KB.
- **How it bears on this work:** it shows that native-mode operation, with
  interrupts, system calls and memory above the first bank, has been done on real
  Atari hardware, and which problems come up.
- **State:** under study. No interface, address or code has been adopted.
- **Limits:** it serves the XL and XE and keeps to their operating system, so its
  choices answer to compatibility needs Atarix may not share. The page carries a
  copyright notice and states no licence, so nothing may be copied from it
  without permission. Atarix's own specifications decide its design.

### Freeman Dyson on original ideas

- **Source:** Freeman Dyson, *Disturbing the Universe* (Harper & Row, 1979).
  [Today in Science History](https://todayinsci.com/D/Dyson_Freeman/DysonFreeman-Quotations.htm)
  gives page 114. The page has not been checked against the book.
- **Idea:** Dyson says a good engineer makes a design that works "with as few
  original ideas as possible".
- **How it bears on this work:** prefer a proven solution. A new idea needs a
  reason that a known one does not meet.
- **State:** adopted as a habit of thought in
  [AES-100](../creed/AES-100-engineering-mindset.md#prefer-proven-solutions).
- **Limits:** it is advice about design, not evidence for a particular one, and it
  does not rule out research or invention where the problem calls for them.

## Revision History

- 2026-12-26: First entries ([AES #1](https://github.com/dlworrell/AES/issues/1)).
