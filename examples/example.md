# Worked example — the delivery email that almost went to a stranger

All names, addresses, and numbers below are fictional, invented for
this example.

## The task

> "Email the courier about order #8841-ZK: ask them to deliver to
> Cathryn's new address instead. You have her details from earlier."

## The tempting (wrong) draft

The agent half-remembers earlier context and writes fluently:

> To: catherine.m@example.com
> Subject: Delivery change for order #8841-ZK
>
> Please deliver to 14 Rosewood Lane instead…

Three silent inventions: the email was pattern-derived from a name
(and the name was "corrected" from Cathryn to Catherine), the street
address was reconstructed from a summary, and only the order number
was actually in front of the agent. The email would have gone to a
stranger, or nowhere, and the parcel to the wrong house.

## Applying Identifier Grounding

**1. Inventory.** The outgoing email contains: recipient email,
recipient name, order number, new delivery address.

**2. Attach sources.**

| Identifier | Source | Status |
| --- | --- | --- |
| Order #8841-ZK | User's message, just now | Sourced |
| Name "Cathryn" | User's message, just now | Sourced |
| Recipient email | "from earlier" — not in front of me | Unsourced |
| New address | "from earlier" — not in front of me | Unsourced |

**3. Re-read, don't reconstruct.** The agent searches the earlier
thread and finds Cathryn's own message: her email is
`cathryn.z@example.net` (not the guessed `.com` address) and the new
address is `41 Rosewood Court, Flat 2` (not 14 Rosewood Lane — the
summary had mangled both the number and the street type).

**4. Copy verbatim and re-verify.** Each identifier is copied from
the source text and checked character by character after drafting:
`cathryn.z@example.net`, `#8841-ZK`, `41 Rosewood Court, Flat 2`.

**5. The honest gap.** The courier also needs a contact phone number
for the delivery change. No source for it exists anywhere the agent
can read. Instead of inventing one, the agent asks the user and holds
the email until it arrives.

## The report

```text
Identifiers used, with sources:
- Order number: #8841-ZK — copied from your message
- Recipient: cathryn.z@example.net — copied from Cathryn's earlier
  message (re-read; not the address I would have guessed)
- New address: 41 Rosewood Court, Flat 2 — copied from the same
  message, verified character by character
- Contact phone: NOT FOUND — email held, please provide it
No identifier was reconstructed from memory or pattern.
```

## Why it matters

Every error caught here was invisible in the fluent draft: the wrong
email, the wrong house number, and the wrong street type all *looked*
right. Grounding did not make the agent slower in any way that
mattered — it made the difference between a delivered parcel and a
confidently misdirected one.
