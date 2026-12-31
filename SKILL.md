---
name: identifier-grounding
description: Ground every name, address, email, phone number, and account or order number in a source you can point to, copying it character for character before it appears in a reply, tool call, form, or file. Use whenever an agent writes or sends an identifier it did not just receive — to stop plausible-looking invented identifiers from silently reaching the wrong person, place, or record.
---

# Identifier Grounding

An invented identifier rarely looks invented. It looks like a perfectly
normal name, a tidy email address, a believable order number — and that
is exactly why it is dangerous: nobody downstream can tell it is wrong
until the message goes to a stranger, the parcel goes to the wrong
street, or the lookup fails on a record that never existed. Fluency is
not a source. If you cannot point to where an identifier came from, you
do not have it.

## 1. Inventory the identifiers before you write

Before composing a reply, tool call, form submission, or file, list
every identifier it will contain:

- Person and organisation names, usernames, and handles
- Postal and email addresses, phone numbers
- Account, order, booking, ticket, case, and reference numbers
- URLs, file paths, IDs, and codes of any kind

Identifiers hide inside ordinary sentences ("send it to Maya at the
usual address"). The inventory step drags them into the open where they
can be checked, instead of letting them ride along on fluency.

## 2. Attach a source to every identifier

For each inventoried identifier, name its source: the message, tool
result, file, or record you read it from, in this task. "I remember it"
is not a source — memory of a conversation is a summary, and summaries
round identifiers into plausible neighbours of themselves.

- **Sourced** — you can point at the exact text you copied.
- **Unsourced** — you are reconstructing it from vibes, pattern, or a
  half-remembered earlier turn. Treat it as unknown, however confident
  it feels. Confidence and correctness are uncorrelated here: the most
  dangerous invented identifier is the one that feels obvious.

## 3. Copy character for character, never retype from memory

Transcribe identifiers by copying, not by retyping what you believe
they say. Retyping invites the classic silent mutations:

- Transposed or dropped digits in numbers and codes
- A familiar spelling substituted for the actual one (Katherine for
  Cathryn, a `.com` for a `.co`)
- Case, hyphen, underscore, and dot changes in handles and emails
- A "corrected" postcode, area code, or street number

If the identifier matters, compare your copy against the source once,
character by character, after writing it — not from memory of having
copied it.

## 4. Never complete a partial identifier by pattern

A partial identifier plus a pattern is a trap. Do not:

- Guess the rest of a truncated order or account number
- Derive an email address from a name and a company domain
- Expand initials into a full name, or a first name into a full name
- Infer a phone number's missing digits, or a URL from a business name
- "Fix" an identifier that looks wrong — the odd spelling may be the
  real one

Pattern-completed identifiers are worse than missing ones: a missing
identifier prompts a question, a completed one prompts a send.

## 5. Re-read the source when it is no longer in front of you

Context gets compacted, summarised, and truncated. An identifier that
was in front of you twenty turns ago may now exist only as a summary's
paraphrase. When the original source is no longer visible:

1. Go back and re-read the message, file, or record.
2. If you cannot re-read it, say the identifier is not in front of you
   and ask, or leave a visible gap — never fill it from the summary.
3. Prefer storing identifiers you will reuse in a durable note, copied
   verbatim, over trusting recall across sessions.

## 6. Handle the unsourced identifier honestly

When an identifier has no source, you have exactly three honest moves:

- **Look it up** in a record, file, or tool result you are allowed to
  read.
- **Ask** the person who owns it, naming precisely what you need.
- **Leave it out and flag the gap** — "I don't have the order number"
  is a complete, useful sentence.

What you may not do is ship a best guess dressed as a fact. If a guess
is genuinely useful as a search hint, label it as a guess and keep it
out of anything sent, submitted, or saved as fact.

## 7. Match the stakes to the check

Not every identifier needs the same ceremony, but the check scales with
what a wrong identifier would do:

- **Casual mention** — a name in conversation: source it, copy it.
- **Anything sent or submitted** — email, message, form, payment,
  booking: copy verbatim and re-verify against the source before
  sending. The recipient cannot un-receive it.
- **Anything saved as a record** — contacts, registries, notes future
  agents will trust: verbatim copy plus a note of where it came from,
  because a wrong identifier saved today becomes tomorrow's "source".

## Output format

When reporting work that involved identifiers, state the grounding
plainly, for example:

```text
Identifiers used, with sources:
- Recipient: <name> — copied from the user's message
- Order number: <number> — copied from the confirmation email
- Delivery address: NOT FOUND — left out, asked the user
No identifier was reconstructed from memory or pattern.
```

## Rules

- No source, no identifier. Fluency, familiarity, and confidence are
  not sources.
- Copy character for character; re-verify after writing, against the
  source, not against your memory of copying.
- Never pattern-complete a partial identifier, and never "correct" an
  odd-looking one without checking the source.
- A summary is not a source. If the original text is gone, re-read it
  or flag the gap.
- A labelled guess may guide a search; it may never be sent, submitted,
  or saved as fact.
- When in doubt, leave it out and say so. A visible gap is recoverable;
  a plausible wrong identifier is not.
