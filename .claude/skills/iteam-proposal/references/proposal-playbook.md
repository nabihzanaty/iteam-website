# Proposal Playbook — what goes in each section

Read alongside `brand.md`. `brand.md` decides how it looks; this decides what it says.

---

## The argument a good iTeamExperts proposal makes

1. We watched your work and here is what it costs you. *(diagnosis, in numbers)*
2. Here is the smallest thing that fixes it. *(scope)*
3. Here is when it goes live and what you keep at each step. *(timeline)*
4. Here is the price, and here is what is explicitly not in it. *(investment)*
5. Here is why you'd rather we did it than someone else. *(proof)*

If a paragraph does not advance one of those five, delete it. A proposal is 6–8 pages, not 20.

---

## Section 1 — Cover

Fill: `PROPOSAL_TITLE`, `PROPOSAL_SUBTITLE`, `ENGAGEMENT_TYPE`, `PROPOSAL_NUMBER`,
`PROPOSAL_DATE`, `VALIDITY_DAYS`, `CLIENT_COMPANY`, `CLIENT_CONTACT`, `CLIENT_EMAIL`,
`AUTHOR_NAME`.

- **Title** names the client's outcome, never the technology.
  Good: *"Cutting quote turnaround from three days to the same afternoon."*
  Bad: *"AI-powered CRM integration proposal."*
- **Subtitle** is one sentence: the scope boundary. *"Connecting the ERP, the CRM and WhatsApp
  into one quoting flow for the Beirut and Dubai sales teams."*
- **`ENGAGEMENT_TYPE`** is one of: Business diagnostic · Automation & integration ·
  Custom CRM · Smart website · Data & dashboards · Social media content · Lead generation ·
  Programme (when it spans more than two of those).
- **`PROPOSAL_NUMBER`** format: `ITE-YYYY-NNN` (e.g. `ITE-2026-014`).
- **Validity** defaults to 30 days.

## Section 2 — What we understand

This is the section that wins the work. It proves you listened.

- **`HEADLINE_PROBLEM`** — the pull quote. One or two sentences, present tense, in the
  client's own vocabulary, describing the daily irritation rather than the abstraction.
  Model it on the site's line: *"Nobody wakes up wanting AI. They want the WhatsApp answered,
  the quote out before lunch, and the stock number to be right."*
- **`CONTEXT_PARAGRAPH`** — 3–5 sentences: what the business does, what has changed recently
  (growth, a new market, a system they bought), and why the current setup stopped coping.
  Name their actual systems.
- **`SYMPTOM`** ×3–5 — concrete, countable observations. Each one should make the reader nod.
  Attach a figure whenever you have one; where you don't, name the frequency.
  *"The same six customer questions are answered by hand across WhatsApp, Instagram and email —
  roughly 200 times a week."*
- **`OUTCOME_FIGURE` / `OUTCOME_LABEL`** ×4 — the after-state as a number plus a plain label.
  *"4.2 hrs" / "saved per salesperson each week"*, *"< 2 min" / "first reply, any channel,
  any hour"*, *"1" / "place the stock number lives"*.
  If a figure is a projection rather than a measurement, say so in `PRICING_NOTE` or the
  assumptions list — never dress an estimate as a result.

## Section 3 — Scope of work

- **`SCOPE_INTRO`** — one sentence stating the boundary and the sequencing principle.
  *"Four workstreams, sequenced so each one is live and earning before the next starts."*
- **Workstreams** — 2–6 cards. Give the first card `class="card card--lead"`.
  - `WORKSTREAM_NAME` — plain: "Quoting workflow", "WhatsApp assistant", "Sales dashboard".
  - `WORKSTREAM_SUMMARY` — 1–2 sentences on what it does for the business, not how it's built.
  - `DELIVERABLE` ×3–6 — the tick list. Concrete nouns. "Quote PDF generated and emailed from
    the CRM", not "automation capabilities".
  - `ICON_PATH` — take one from the icon table in `brand.md` §7. Don't draw new ones.
- The four-step flow strip (Diagnose / Quantify / Design / Prove) is fixed boilerplate.
  Leave it exactly as it is.

## Section 4 — Timeline

Phases use the brand's standard shape unless the engagement genuinely differs:

| `PHASE_WHEN` | `PHASE_NAME` | typical `PHASE_DELIVERABLE` |
|---|---|---|
| Week 1–2 | Business diagnostic | A written diagnostic, a process map and a costed opportunity list. Yours to keep, whatever you decide next. |
| Week 3–6 | First workflow live | One production workflow, its documentation, and before-and-after numbers. |
| Week 7–14 | Roll out the rest | The wider platform, staff training and an adoption plan per team. |
| Ongoing | Run and improve | Monthly reporting, agreed response times and a quarterly roadmap you sign off. |

- Adjust the week ranges to the real scope; keep the "You receive" column filled for every
  phase — a phase with nothing handed over is a phase the client cannot judge.
- **`CLIENT_DEPENDENCIES`** is not optional. Name what you need and by when: system access and
  credentials, a named decision-maker, sample data, sign-off turnaround. This is what protects
  the timeline later.

## Section 5 — Investment

**Structure**
- One `table-head` + table per priced section, mirroring the workstreams in Scope. A reader
  must be able to line up a scope card with a price block.
- Every line item gets a one-sentence `ITEM_DESCRIPTION`. A bare title invites a haggle.
- `UNIT` is one of: project · phase · workflow · integration · page · day · month · user.
- Subtotal row per section, then the dark `.totals` box.
- **Recurring costs live in their own "Ongoing — billed monthly" table** and are never folded
  into the grand total. Mixing capex and opex is the fastest way to lose a budget conversation.
- Delete the discount and VAT rows from `.totals` when they don't apply — don't leave a `0`.

**Currency & formatting**
- Default USD. Thousands separators always: `$12,500`, never `$12500`.
- Right-align every numeric column (`class="num-col"` is already tabular-figures).
- Lebanon: VAT 11% where invoiced locally. UAE/KSA: VAT 5% / 15%. State it or omit the row.

**Pricing discipline**
- If the user gave prices, use them verbatim. Do not "improve" them.
- If they didn't, ask. Only estimate when explicitly told to, and then round to clean
  numbers ($4,500 not $4,380) and add a `PRICING_NOTE` saying the figures are indicative and
  benchmarked, with the market and date.
- **`PRICING_NOTE`** also carries exclusions that are cost-shaped rather than scope-shaped:
  third-party licences, ad spend, SMS/WhatsApp API fees, hosting.

**Payment schedule** — default 30 / 40 / 30:
- 30% — on signature, to schedule the team
- 40% — on first workflow live in production
- 30% — on final handover and documentation

Give each milestone its currency amount as well as the percentage. Milestones are taken on the
**net figure** — subtotal after any discount, before tax — and tax is added to each invoice.
So the three amounts sum to the net, not to the grand total. If that isn't obvious from the
numbers, say so in one line under the cards.

**Out-of-scope callout** is fixed boilerplate. Never remove it; you may add client-specific
exclusions to it.

## Section 6 — Why us, terms, signature

- The six "Why companies pick us" cards and the stat rail are fixed brand boilerplate. Reorder
  them so the most relevant one is first; don't rewrite them.
- **Assumptions** — 3–8 numbered items, project-specific ones first. Cover anything that would
  change the price if it turned out to be false: data volumes, number of integrations, who
  supplies content, licence ownership, environment access, review turnaround, language scope
  (Arabic adds work — say so).
- The last three standing clauses (validity, non-binding, IP handover) are always included.

## Section 7 — Closing

**`NEXT_STEP`** is a single concrete action with an owner and a date.
*"Reply to this email and we'll hold two consultant-days in the week of 6 October. If you'd
rather talk it through first, a 30-minute call this week is enough to confirm scope."*

Never end on "We look forward to hearing from you."

---

## Service-line boilerplate

Copy these when a workstream matches a standard service. Edit for the client's specifics —
they are starting points, not fill-ins.

**Automation & integration** — CRM and ERP integrations, smart chatbots, ticketing and
voicebots, connecting daily workflows across every channel your customers use.
*Frame:* "Most companies don't have a software problem, they have a handover problem: the
order lives in one system, the customer in another, and a person copies between them. We
remove that person from the middle."
*Typical deliverables:* CRM ↔ ERP ↔ finance sync · WhatsApp, web chat and Instagram bots ·
voicebots for inbound calls · ticketing and SLA routing · quote, invoice and approval flows ·
human handoff with full context.

**Consultation & business excellence** — process and cost diagnostics, AI opportunity
assessment, tool and vendor selection, team training and adoption plans.
*Frame:* "Before anything gets built, we sit with your team and find where the money and the
hours actually leak. You get a written diagnosis with a ranked list, not a sales deck."

**Modern, smart websites** — marketing sites and landing pages, built-in AI assistant and lead
capture, Arabic and English with RTL, analytics and conversion tracking.
*Frame:* "A site that loads fast, ranks, and answers questions at 2am. We build the assistant
and the tracking into the page rather than bolting a widget on afterwards."

**Custom CRM** — pipelines, quotes and approvals, role-based access and audit trails, WhatsApp
and email threading, migration from spreadsheets or HubSpot.
*Frame:* "Off-the-shelf CRMs ask you to change how you sell. When your pipeline is genuinely
different — distributors, projects, tenders, service contracts — we build to it instead."

**Data analytics** — executive and operations dashboards, sales/service/stock reporting,
automated weekly digests, data cleanup and deduplication.
*Frame:* "Your systems already hold the answer to most management questions. We join the
sources, agree the definitions, and put the numbers somewhere people check on Monday morning."

**Social media content** — monthly content plans by topic, carousels, reel scripts and
captions, Arabic and English copy, scheduling and performance review.
*Frame:* "Posting is not the hard part — deciding what is worth posting is."

**Lead generation** — target list building and enrichment, outbound sequences that get
answered, inbound capture and instant qualification, booked meetings straight into the CRM.
*Frame:* "Qualified conversations, not scraped lists."

---

## Final check before you hand it over

- [ ] Every `{{PLACEHOLDER}}` is gone — search the file for `{{` and for `REPEAT`.
- [ ] Every `<!-- REPEAT ... -->` comment block has been expanded or removed.
- [ ] Line totals = qty × unit price; section subtotals = sum of lines; grand total = sum of
      subtotals (± discount, + tax). Re-add them.
- [ ] Payment milestone amounts sum to the net (subtotal after discount, before tax).
- [ ] Recurring costs are outside the grand total.
- [ ] The client's company name is spelled correctly everywhere, including the running headers
      and the signature block.
- [ ] No banned word from `brand.md` §9 (seamless, leverage, cutting-edge, unlock, empower…).
- [ ] Dark cover and closing use the `-reverse` logo files; light pages use `logo-icon.png`.
- [ ] Assets inlined — the file opens correctly when moved to another folder.
- [ ] Print check: open, Ctrl+P, confirm the cover fills one sheet and no table splits badly.
