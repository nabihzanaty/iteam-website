---
name: iteam-proposal
description: >
  Create client-facing proposals, quotes, scopes of work and estimates for iTeamExperts —
  the Beirut-based consulting, automation and AI agency — using its real logo, colours,
  fonts and UI components. Use whenever the user asks to write up a proposal, put together
  a quote, draft a scope of work, price an engagement, make an offer document, or produce a
  proposal PDF for a client. Also use for any other branded iTeamExperts document (one-pager,
  statement of work, engagement summary, capability deck cover) that needs the agency's visual
  identity. Trigger on "proposal", "quote", "SOW", "scope of work", "estimate", "offer",
  "pitch document" together with iTeamExperts, iTeam, "the agency", "our brand", or a client
  name. Output is a single self-contained HTML file that prints to PDF.
---

# iTeamExperts Proposal Skill

Produces a branded, print-ready HTML proposal. The brand system here was extracted from the
production logo files and the live marketing site — treat it as fact, not as a suggestion,
and do not substitute colours, fonts or radii from memory.

## Files in this skill

| Path | What it is | When to read it |
|---|---|---|
| `references/brand.md` | The full brand system — logo rules, colour tokens, type scale, every UI component with its CSS, icons, motion, voice, verified company facts. | Read before writing any HTML. Read in full for any non-proposal document. |
| `references/proposal-playbook.md` | Section-by-section content guidance, service-line boilerplate, pricing rules, final checklist. | Read before writing copy. |
| `assets/proposal-template.html` | The complete 7-page template with `{{PLACEHOLDERS}}`. Already carries the whole design system inline. | Copy this — never rebuild the CSS from scratch. |
| `assets/logo-full.png`, `logo-icon.png` | Logo for light backgrounds. | — |
| `assets/logo-full-reverse.png`, `logo-icon-reverse.png` | Knockout logo for the dark cover and closing pages. | — |
| `scripts/inline-assets.py` | Turns local image references into base64 data URIs. | Final step, always. |
| `examples/example-proposal.html` | A complete worked proposal — a fictional trading company, four workstreams, three priced phases. | Skim when you want to see the tone and density a finished one should have. |

---

## Step 1 — Gather the brief

Pull everything you can from what the user has already given you (notes, an email thread, a
call transcript, a previous proposal). Then ask **only** for what is genuinely missing, in one
message rather than several.

**Must have:**
- Client company, contact person and title
- What problem the engagement solves, in the client's terms
- The workstreams / deliverables
- Prices — or explicit permission to estimate them
- Proposal date and currency

**Nice to have — use the defaults if not supplied:**
| Field | Default |
|---|---|
| `PROPOSAL_NUMBER` | `ITE-<year>-<next number>` |
| `VALIDITY_DAYS` | 30 |
| Currency | USD |
| Tax | none (omit the row) |
| Payment schedule | 30 on signature / 40 on first workflow live / 30 on handover |
| Timeline shape | Week 1–2 diagnostic · Week 3–6 first workflow live · Week 7–14 roll out · Ongoing |
| `AUTHOR_NAME` | ask — don't invent a person |

**Never invent:** a client's staff names, case-study clients, certifications, team size, or
outcome figures attributed to past projects. If a number would be a projection, label it one.

## Step 2 — Price it

If the user supplied prices, use them exactly as given.

If they asked you to estimate, say plainly in your reply that the figures are indicative, put
the same caveat in `PRICING_NOTE`, and follow the pricing rules in the playbook (clean rounded
numbers, recurring costs in a separate table, licences and ad spend called out as excluded).
If the user gave no prices and no permission to estimate, ask before generating — a proposal
with invented money in it is worse than a late one.

Then compute and check: line totals, section subtotals, grand total, tax, and the payment
milestone amounts. Arithmetic errors are the one defect a client always notices.

## Step 3 — Build the file

1. Read `references/brand.md` and `references/proposal-playbook.md`.
2. Copy `assets/proposal-template.html` to the output path — do not author a new document.
3. Fill every `{{PLACEHOLDER}}`.
4. Expand each `<!-- REPEAT ... -->` block to the real number of items, then delete the
   comment. Delete whole optional blocks that don't apply (the retainer table, the discount
   row, the VAT row) rather than leaving them empty or zeroed.
5. Keep the fixed boilerplate exactly as written: the Diagnose/Quantify/Design/Prove strip,
   the six "Why companies pick us" cards, the stat rail, the out-of-scope callout, the three
   standing terms.
6. Add or remove `.page` sections freely — each one is a printed sheet — but keep the running
   `.page-head` on every inner page.

**Output path:** `proposals/proposal-<ClientName>-<YYYY-MM-DD>.html` in the working directory.
Create the folder if needed.

## Step 4 — Inline the assets

```bash
python .claude/skills/iteam-proposal/scripts/inline-assets.py proposals/proposal-Acme-2026-09-23.html
```

This rewrites the logo `src` attributes to base64 data URIs so the file survives being emailed
or moved. It prints a `MISSING` line and exits non-zero if a reference can't be resolved —
fix those before handing the file over. Expect roughly +250 KB.

## Step 5 — Verify, then hand over

Work through the checklist at the end of `references/proposal-playbook.md`. At minimum:
grep the file for `{{` and for `REPEAT` and confirm both return nothing, re-add the totals,
and check the client's name is spelled right in the running headers and the signature block.

Then tell the user the path and one line on how to get the PDF:
*"Open it in Chrome and press Ctrl+P → Save as PDF. A4, default margins, and turn on
'Background graphics' so the dark cover prints."*

---

## Design rules you must not break

These are the ones that make a document look like iTeamExperts rather than a generic template:

- **Radius is 3px.** Everywhere except chips (`999px`) and circles. No 8px, no 12px.
- **The cyan button has dark text**, not white: `background:var(--signal); color:var(--ink)`.
- **Cyan is an accent, not a body colour.** Fills, 3px top-borders, 4px left-borders, icons,
  rules, and large display numbers on dark. Never cyan body text on white.
- **Cards carry a 3px accent top-border** — `--ink` by default, `--signal` on the lead card.
- **Tables are introduced by a light `--signal-tint` title bar with a 4px cyan left border**,
  never by a second dark band stacked on the dark table header.
- **The dark cover and closing pages use `logo-full-reverse.png`.** The deep blue logo on navy
  fails contrast.
- **Lexend for headings, numbers, labels and buttons; Source Sans 3 for body and tables.**
  Nothing else, and nothing below 13px.
- **Spacing comes from the 8px scale** (`--s1`…`--s12`). No arbitrary pixel values.
- **Animations are screen-only** and already disabled in the template's `@media print`.

## Voice

Concrete, unhedged, a little blunt. Lead with the client's symptom, put numbers on claims,
name what the client keeps at every phase, and admit limits. No "seamless", "leverage",
"cutting-edge", "unlock", "empower", "world-class". No exclamation marks, no emoji.
Full guidance in `brand.md` §9.

## Other iTeamExperts documents

For a one-pager, SOW, capability deck cover or any other branded artefact: read
`references/brand.md`, lift the `:root` token block and the component CSS from
`assets/proposal-template.html`, and build from those. The tokens, the 3px radius, the logo
rules and the voice apply to every document the agency puts its name on.
