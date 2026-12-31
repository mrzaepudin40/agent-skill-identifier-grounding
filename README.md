# 🪪 Identifier Grounding — an agent skill

![Agent Skill](https://img.shields.io/badge/Agent%20Skill-SKILL.md-6f42c1)
![Daily Drop #018](https://img.shields.io/badge/Daily%20Drop-%23018-blue)
![Validator Passing](https://img.shields.io/badge/Validator-Passing-brightgreen)
![License MIT](https://img.shields.io/badge/License-MIT-yellow)
![GitHub stars](https://img.shields.io/github/stars/mrzaepudin40/agent-skill-identifier-grounding?style=social)
![Last commit](https://img.shields.io/github/last-commit/mrzaepudin40/agent-skill-identifier-grounding)

> The email was polite, the address looked right, and it went to a
> stranger — because the agent had reconstructed the address from
> memory instead of copying it from the thread.

**Identifier Grounding** is a drop-in agent skill (`SKILL.md`) that
stops agents from inventing plausible-looking names, addresses, emails,
phone numbers, and account or order numbers. Every identifier gets
inventoried before writing, attached to a source you can point to,
copied character for character, and re-verified before anything is
sent, submitted, or saved. No source, no identifier.

## ✨ What it does

- 📋 **Inventory first** — every name, address, number, handle, and code
  in the outgoing text is listed before composing, so identifiers
  cannot hide inside fluent sentences.
- 🔗 **A source for each one** — the exact message, tool result, or
  record it was copied from. "I remember it" is not a source.
- ✂️ **Copy, never retype** — character-for-character transcription,
  then a re-check against the source, killing transposed digits and
  familiar-spelling substitutions.
- 🚫 **No pattern completion** — never derive an email from a name,
  guess the rest of a truncated order number, or build a URL from a
  business name.
- 🔁 **Re-read after compaction** — a summary is not a source; when the
  original text is gone, go back and read it or flag the gap.
- 🕳️ **Honest gaps** — look it up, ask, or leave it out and say so. A
  visible gap is recoverable; a plausible wrong identifier is not.
- ⚖️ **Stakes-matched checks** — casual mention, sent message, and
  saved record each get the verification their consequences deserve.

## 🔀 Workflow

```mermaid
flowchart TD
    A[Draft reply, tool call,<br/>form, or file] --> B[Inventory every identifier<br/>it will contain]
    B --> C{Source in front of you<br/>for each one?}
    C -->|Yes| D[Copy character<br/>for character]
    C -->|No, but re-readable| E[Re-read the message,<br/>file, or record]
    E --> D
    C -->|No source available| F{Can you look it<br/>up or ask?}
    F -->|Yes| G[Look it up / ask<br/>then copy verbatim]
    F -->|No| H[Leave it out<br/>flag the gap visibly]
    D --> I[Re-verify copy against<br/>the source, not memory]
    G --> I
    I --> J{Anything sent, submitted,<br/>or saved as a record?}
    J -->|Yes| K[Final verbatim check<br/>before it leaves]
    J -->|No| L[Ship]
    K --> L
    H --> L
```

## 🚀 Quick start

1. Copy `SKILL.md` into your agent's skill directory (or paste its
   contents into your system prompt).
2. Tell your agent: *"Before you send or save anything containing a
   name, address, or number, follow the Identifier Grounding skill."*
3. Run the package validator any time:

   ```bash
   python3 scripts/validate_skill.py
   ```

4. See [`examples/example.md`](examples/example.md) for a complete
   worked example: a delivery email where one identifier is sourced,
   one is re-read, and one is honestly left as a gap.

## 📤 Output contract

Work done under this skill reports its grounding explicitly:

- Every identifier used, with the source it was copied from.
- Every identifier not found, named as a gap — never silently filled.
- Confirmation that copies were re-verified against their sources.
- Any guess clearly labelled as a guess and kept out of anything sent,
  submitted, or saved as fact.

## ✅ Quality checklist

- [ ] All identifiers inventoried before composing
- [ ] Each identifier has a named, pointable source
- [ ] Copies made character for character, not retyped from memory
- [ ] No partial identifier completed by pattern
- [ ] No odd-looking identifier "corrected" without checking the source
- [ ] Summaries never treated as sources; originals re-read when gone
- [ ] Unsourced identifiers looked up, asked about, or flagged as gaps
- [ ] Sent/submitted/saved identifiers re-verified verbatim at the end

## 📚 About this series

Part of the **Daily Agent Skill** series: one original, non-duplicate
agent skill published every day. Drop #018.

## 📄 License

MIT — see [LICENSE](LICENSE). Copy it, adapt it, ship it.
