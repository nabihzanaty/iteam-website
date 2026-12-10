# iTeamExperts — Brand & UI System

Extracted from the production logo files (`logo-full.png`, `logo-icon.png`) and the live
marketing site (`index.html`). This is the single source of truth for any iTeamExperts
document. Do not invent colours, fonts, radii or shadows that are not listed here.

---

## 1. Logo

### Files (in `assets/`)

| File | Use |
|---|---|
| `logo-full.png` | 1407×445. Mark + "ITEAM EXPERTS" wordmark. Default logo, light backgrounds. |
| `logo-icon.png` | 444×445. Mark only (circle + bar chart + rising arrow). Favicons, avatars, small headers, watermark. |
| `logo-full-reverse.png` | Knockout wordmark — deep blue and black render white, the cyan arrow stays cyan. **Use on the dark navy cover and any `--ink` surface.** |
| `logo-icon-reverse.png` | Knockout mark only, for dark surfaces. |

### The mark

An open circle enclosing a three-bar ascending chart with a cyan arrow sweeping up and
through the circle. "Growth measured, then accelerated" — it is the visual argument the whole
brand makes, so never redraw or simplify it.

### Wordmark lockup

`ITEAM` is set in heavy sans, deep blue `#176A8A`. `EXPERTS` sits beneath in a wide-tracked
serif, black. When the logo is reproduced as live HTML text (header/footer of the website),
the convention is `<b>iTeam</b><span>Experts</span>` — bold + light weight, Lexend, one word,
no space.

### Rules

- **Clear space**: minimum the height of the "I" in ITEAM on every side.
- **Minimum size**: full logo 140px wide on screen / 32mm in print. Mark alone 24px.
- Never stretch, rotate, recolour, add effects, place on a busy photo, or put the light
  version on a light background.
- On `--ink` (#0B1D33) always use the `-reverse` file. The deep blue `#176A8A` on navy fails
  contrast.
- In proposals the mark alone may be used at ~6% opacity as a large background watermark on
  the cover — this is the only permitted transparency treatment.

---

## 2. Colour

### Core palette (sampled from the logo)

| Token | Hex | Where it comes from | Use |
|---|---|---|---|
| `--brand` | `#176A8A` | 68% of logo pixels — the ITEAM wordmark and circle | Primary brand blue. Section markers, table headers, links, chart series 1. |
| `--signal` | `#16AEC5` | 10% of logo pixels — the arrow and bars | Accent cyan. Primary CTA fill, top-borders, rules, numbers that matter, chart series 2. |
| `--ink` | `#0B1D33` | site `--ink` / `theme-color` | Near-black navy. Cover background, all headings, dark sections. |

### Full token set — paste this `:root` block into every document

```css
:root{
  /* brand */
  --brand:#176A8A;        /* logo deep blue — primary */
  --brand-deep:#146482;   /* pressed / darker fill */
  --signal:#16AEC5;       /* logo cyan — accent, CTA */
  --signal-soft:#3FC3D9;  /* hover on signal */
  --signal-tint:#E8F7F9;  /* 8% cyan wash — subtotal rows, chips, callouts */

  /* neutrals */
  --ink:#0B1D33;          /* headings, cover, dark sections */
  --ink-2:#16324F;        /* raised surface on dark */
  --ink-3:#1E3A56;
  --body:#22384F;         /* body copy on light */
  --muted:#566B80;        /* secondary copy, captions */
  --rule:#C7D3E0;         /* 1px borders on light */
  --rule-dark:#2A4A69;    /* 1px borders on dark */
  --paper:#F1F4F8;        /* tinted section background */
  --white:#FFFFFF;

  /* text on dark */
  --on-dark:#C7D3E0;
  --on-dark-muted:#8FA6BC;

  /* status */
  --ok-bg:#EAF5EE; --ok-line:#9CCBAE; --ok-ink:#1B4B30;
  --warn-bg:#FDECE6; --warn-line:#F0A98D; --warn-ink:#8A2C0B;
}
```

### Usage ratio

Roughly **70% neutral / 22% ink+brand / 8% signal**. Cyan is the accent that earns attention;
if a page has more than a few cyan elements it has none.

### Pairings that are approved

- `--signal` fill with `--ink` text (this is the primary button — dark text on cyan, **not** white).
- `--ink` fill with `--white` text.
- `--brand` fill with `--white` text (table headers).
- `--signal-tint` fill with `--ink` text (subtotal rows, chips).
- `--white`/`--paper` with `--body` text, `--ink` headings, `--muted` captions.

### Never

- Cyan text on white at body size (contrast fails). Cyan is for fills, rules, icons, and
  large display numbers on dark only.
- Gradients other than the one permitted cover mesh (see §5).
- Any colour outside this table, including "close enough" greys.

---

## 3. Typography

```html
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Lexend:wght@300;400;500;600;700&family=Source+Sans+3:wght@400;600&display=swap" rel="stylesheet">
```

```css
--display:'Lexend',system-ui,sans-serif;      /* headings, numbers, buttons, labels */
--text:'Source Sans 3',system-ui,sans-serif;  /* body copy, tables, captions */
```

### Scale

| Role | Family | Size | Weight | Tracking | Colour |
|---|---|---|---|---|---|
| Cover title | Lexend | 44–56px | 700 | −0.022em | `--white` |
| H1 | Lexend | 40px | 700 | −0.022em | `--ink` |
| H2 / section title | Lexend | 28px | 600 | −0.015em | `--ink` |
| H3 / card title | Lexend | 18px | 600 | normal | `--ink` |
| H4 / sub-label | Lexend | 16px | 600 | normal | `--ink` |
| Eyebrow / kicker | Lexend | 12px | 600 | 0.14em, UPPERCASE | `--signal` on dark, `--brand` on light |
| Body | Source Sans 3 | 15–16px | 400 | normal | `--body` |
| Table cell | Source Sans 3 | 14px | 400 | normal | `--body` |
| Caption / footnote | Source Sans 3 | 12–13px | 400 | normal | `--muted` |
| Big stat number | Lexend | 30–34px | 600 | normal | `--ink` or `--white` |
| Grand total | Lexend | 30px | 700 | normal | `--signal` |

- Line height: 1.15 headings, 1.6 body, 1.45 pull quotes.
- **Never set body copy below 13px** — proposals get printed.
- Paragraph measure caps at `66ch`. Pull quotes at `42ch`.
- Body copy is never centred and never justified. Left-aligned only.

---

## 4. Geometry, spacing, depth

```css
--s1:8px; --s2:16px; --s3:24px; --s4:32px; --s6:48px; --s8:64px; --s12:96px;
```

Every margin, padding and gap is a token from this 8px scale. No arbitrary values.

**Radius is the brand's strongest signal: 3px.** The identity is engineered, not friendly.

| Element | Radius |
|---|---|
| Cards, buttons, inputs, tables, callouts | `3px` |
| Chips / pills | `999px` (the only exception) |
| Circles (mark, dots, avatars) | `50%` |

Nothing else is rounded. No 8px, 12px or 16px radii anywhere.

**Borders** are 1px `--rule` on light and 1px `--rule-dark` on dark. The signature move is a
**3px accent top-border** on cards: `--ink` by default, `--signal` when the card is the hero
of its group, `--brand` for a neutral emphasis.

**Shadows** — only three, and only on screen (they are stripped in `@media print`):

```css
--shadow-sm:0 6px 24px rgba(11,29,51,.07);
--shadow-md:0 18px 40px rgba(11,29,51,.16);
--shadow-lg:0 22px 44px rgba(11,29,51,.14);
```

Hover lift is `translateY(-4px)` with `--shadow-lg`, over `.25s ease`. Cyan buttons lift with
a coloured shadow: `0 10px 26px rgba(22,174,197,.32)`.

---

## 5. Signature surfaces

### The dark section

Background `--ink`, body text `--on-dark`, headings `--white`, muted `--on-dark-muted`,
dividers `--rule-dark`. Used for the cover, the "how we work" section and the legal footer.

### The blueprint grid (cover / dark hero only)

The one permitted decorative texture — a faint engineering grid that fades out radially:

```css
.grid-bg::before{
  content:"";position:absolute;inset:0;pointer-events:none;opacity:.55;
  background-image:linear-gradient(var(--rule-dark) 1px,transparent 1px),
                   linear-gradient(90deg,var(--rule-dark) 1px,transparent 1px);
  background-size:104px 104px;
  -webkit-mask-image:radial-gradient(115% 85% at 72% 8%,#000 18%,transparent 72%);
          mask-image:radial-gradient(115% 85% at 72% 8%,#000 18%,transparent 72%);
}
```

### The glass badge (dark surfaces only)

```css
.badge{background:rgba(22,50,79,.78);backdrop-filter:blur(10px);
  border:1px solid var(--rule-dark);border-radius:3px;padding:12px 16px;
  box-shadow:0 12px 30px rgba(3,10,20,.45)}
.badge i{width:8px;height:8px;border-radius:50%;background:var(--signal)}
```

---

## 6. UI component specs

### Buttons

```css
.btn{display:inline-flex;align-items:center;justify-content:center;min-height:52px;
  padding:14px 28px;font-family:var(--display);font-weight:600;font-size:16px;
  border-radius:3px;border:2px solid transparent;cursor:pointer;text-decoration:none;
  transition:background-color .18s ease,border-color .18s ease,color .18s ease,
             transform .18s ease,box-shadow .18s ease}
.btn-primary{background:var(--signal);color:var(--ink);border-color:var(--signal)}
.btn-primary:hover{background:var(--signal-soft);border-color:var(--signal-soft);
  transform:translateY(-2px);box-shadow:0 10px 26px rgba(22,174,197,.32)}
.btn-ink{background:var(--ink);color:var(--white);border-color:var(--ink)}
.btn-ink:hover{background:var(--ink-2);border-color:var(--ink-2)}
.btn-ghost{background:transparent;color:var(--white);border-color:var(--rule-dark)}
.btn-ghost:hover{border-color:var(--rule);background:rgba(255,255,255,.07)}
```

Note the 2px border and the **dark label on the cyan button**.

### Card

```css
.card{background:var(--white);border:1px solid var(--rule);
  border-top:3px solid var(--ink);border-radius:3px;padding:var(--s4);
  transition:transform .25s ease,box-shadow .25s ease,border-color .25s ease}
.card:hover{transform:translateY(-5px);box-shadow:var(--shadow-lg);border-color:var(--signal)}
.card h3{margin-bottom:6px}
.card p{color:var(--muted);font-size:15px}
.card--lead{border-top-color:var(--signal)}   /* the hero card of a group */
```

### Tick list (inside cards)

A 8×2px cyan dash, not a bullet or a checkmark glyph:

```css
.ticks{list-style:none;margin-top:auto;padding-top:var(--s2);
  border-top:1px solid var(--rule);font-size:14px;color:var(--body)}
.ticks li{padding:3px 0 3px 18px;position:relative}
.ticks li::before{content:"";position:absolute;left:0;top:12px;
  width:8px;height:2px;background:var(--signal)}
```

### Stat rail

```css
.rail{background:var(--ink-2);color:var(--on-dark);border-top:1px solid var(--rule-dark)}
.rail ul{list-style:none;display:grid;grid-template-columns:repeat(4,1fr)}
.rail li{padding:var(--s4) var(--s3);border-left:1px solid var(--rule-dark)}
.rail li:first-child{border-left:0;padding-left:0}
.rail .num{font-family:var(--display);font-size:30px;font-weight:600;color:var(--white);display:block}
.rail .lbl{font-size:14px;color:var(--on-dark-muted);display:block;margin-top:6px}
```

### Statement / pull quote

```css
.statement{border-left:4px solid var(--signal);padding:var(--s1) 0 var(--s1) var(--s3);
  font-family:var(--display);font-size:22px;font-weight:300;line-height:1.45;max-width:42ch}
```

### Phase row (timeline)

Three columns — when | what | what you receive — separated by hairlines, no dots or connectors.

```css
.phase{display:grid;grid-template-columns:150px 1fr 190px;gap:var(--s4);
  padding:var(--s4) 0;border-top:1px solid var(--rule);align-items:start}
.phase:last-child{border-bottom:1px solid var(--rule)}
.phase-when{font-family:var(--display);font-size:16px;font-weight:600;color:var(--brand)}
.phase-out{font-size:13px;color:var(--muted);border-left:1px solid var(--rule);padding-left:var(--s3)}
```

On dark, swap `--rule`→`--rule-dark`, `--brand`→`--signal`, `--muted`→`--on-dark-muted`.

### Flow step (4-across process strip)

```css
.flow{display:grid;grid-template-columns:repeat(4,1fr);gap:var(--s2)}
.flow-step{background:var(--ink-2);border:1px solid var(--rule-dark);border-radius:3px;
  padding:var(--s3);position:relative}
.flow-step::after{content:"";position:absolute;top:50%;right:calc(var(--s2) * -1 - 1px);
  width:16px;height:1px;background:var(--rule-dark)}     /* hairline connector */
.flow-step:last-child::after{display:none}
.flow-tag{font-family:var(--display);font-size:13px;color:var(--signal);
  display:block;margin-bottom:8px}
```

### Chips

```css
.chips li{font-family:var(--display);font-size:14px;font-weight:500;color:var(--ink);
  background:var(--white);border:1px solid var(--rule);border-radius:999px;padding:9px 16px}
.chips li:hover{border-color:var(--signal);background:var(--signal-tint)}
```

### Table

```css
table{width:100%;border-collapse:collapse;font-size:14px;
  border:1px solid var(--rule);border-radius:3px;overflow:hidden}
thead th{background:var(--brand);color:var(--white);font-family:var(--display);
  font-weight:600;font-size:13px;text-align:left;padding:12px 14px}
tbody td{padding:12px 14px;border-top:1px solid var(--rule);vertical-align:top}
tbody tr:nth-child(even){background:#FAFCFD}
.num-col{text-align:right;font-variant-numeric:tabular-nums;white-space:nowrap}
.subtotal td{background:var(--signal-tint);font-weight:600;color:var(--ink);
  font-family:var(--display)}
```

A table is always introduced by a **section title bar**, never by a second dark band:

```css
.table-head{background:var(--signal-tint);border-left:4px solid var(--signal);
  color:var(--ink);font-family:var(--display);font-weight:600;font-size:16px;
  padding:12px 16px;margin-bottom:0}
```

### Callout

```css
.callout{background:var(--paper);border:1px solid var(--rule);
  border-left:4px solid var(--signal);border-radius:3px;padding:var(--s3);font-size:14px}
.callout--warn{background:var(--warn-bg);border-color:var(--warn-line);
  border-left-color:var(--warn-ink);color:var(--warn-ink)}
.callout--ok{background:var(--ok-bg);border-color:var(--ok-line);
  border-left-color:var(--ok-ink);color:var(--ok-ink)}
```

### Form field

```css
.field label{font-family:var(--display);font-weight:600;font-size:15px;color:var(--ink)}
.field input,.field select,.field textarea{font-family:var(--text);font-size:16px;
  color:var(--body);background:var(--white);border:1px solid var(--rule);
  border-radius:3px;padding:13px 14px;min-height:50px;width:100%}
.field input:focus{border-color:var(--ink)}
:focus-visible{outline:3px solid var(--signal);outline-offset:3px;border-radius:2px}
```

---

## 7. Icons

Line icons only. No filled shapes, no emoji, no icon fonts. Inline SVG:

```html
<svg viewBox="0 0 24 24" aria-hidden="true"
     style="width:28px;height:28px;stroke:var(--signal);stroke-width:2;fill:none;
            stroke-linecap:round;stroke-linejoin:round">…</svg>
```

`stroke: var(--ink)` inside light cards, `var(--signal)` for accent and on dark. 24px grid,
2px stroke, round caps and joins, never scaled below 18px or above 36px.

Working icons lifted from the site — reuse rather than draw new ones:

| Meaning | Path |
|---|---|
| Integration / nodes | `<circle cx="12" cy="12" r="2.6"/><circle cx="4.5" cy="6" r="2"/><circle cx="19.5" cy="6" r="2"/><circle cx="4.5" cy="18" r="2"/><circle cx="19.5" cy="18" r="2"/><path d="M6.2 7.4l3.9 3.2M17.8 7.4l-3.9 3.2M6.2 16.6l3.9-3.2M17.8 16.6l-3.9-3.2"/>` |
| Consulting / strategy | `<path d="M12 3v3M12 18v3M3 12h3M18 12h3M5.6 5.6l2.1 2.1M16.3 16.3l2.1 2.1M18.4 5.6l-2.1 2.1M7.7 16.3l-2.1 2.1"/><circle cx="12" cy="12" r="3.2"/>` |
| Website | `<rect x="3" y="4" width="18" height="16" rx="1.5"/><path d="M3 9h18M7 6.5h.01M9.5 6.5h.01"/><path d="M8 13.5h5M8 16.5h8"/>` |
| CRM | `<path d="M4 6h7v12H4zM13 6h7v5h-7zM13 13h7v5h-7z"/>` |
| Analytics | `<path d="M4 19V10M10 19V5M16 19v-6M22 19H2"/><circle cx="16" cy="9" r="1.6"/>` |
| Content | `<rect x="4" y="4" width="16" height="16" rx="2"/><path d="M4 15l4.5-4.5 4 4 3-3L20 15"/><circle cx="14.5" cy="8.5" r="1.4"/>` |
| Lead gen | `<path d="M3 5h18l-7 8v6l-4 2v-8z"/>` |
| Check / approved | `<path d="M20 7L10 17l-5-5"/>` |
| Time | `<circle cx="12" cy="12" r="8.5"/><path d="M12 7.5V12l3 2"/>` |
| Document | `<path d="M6 4h9l4 4v12H6z"/><path d="M14 4v5h5M9 13h6M9 16.5h6"/>` |
| Warning | `<circle cx="12" cy="12" r="9"/><path d="M12 7v6M12 16.5h.01"/>` |
| Support / people | `<path d="M17 20v-2a3 3 0 00-3-3H7a3 3 0 00-3 3v2"/><circle cx="10.5" cy="8" r="3.2"/><path d="M19 11h3M20.5 9.5v3"/>` |

---

## 8. Motion

Screen only — every animation must be disabled in `@media print` and under
`prefers-reduced-motion: reduce`.

```css
@keyframes rise{from{opacity:0;transform:translateY(14px)}to{opacity:1;transform:none}}
.reveal{opacity:0;transform:translateY(22px);
  transition:opacity .6s ease,transform .6s cubic-bezier(.2,.7,.3,1)}
.reveal.is-visible{opacity:1;transform:none}
```

Stagger siblings by 60ms, never more than 4 steps. Hover transitions 0.18–0.25s ease.

---

## 9. Voice

The brand writes the way a senior consultant talks in a meeting: concrete, unhedged, a little
blunt, never hyped.

**Do**
- Lead with the client's symptom, not your capability. *"Leads arrive at 9pm and get a reply
  at 11am, by which time they've booked elsewhere."*
- Put numbers and durations on claims. "Week 3–6", "68% of routine tickets", "4.2 hrs".
- Name the deliverable the client keeps: *"You receive: a written diagnostic, a process map
  and a costed opportunity list. Yours to keep, whatever you decide next."*
- Admit limits. *"If automation isn't the answer, we say so — and that has happened."*
- Use en dashes with spaces ( – ) and the Oxford comma sparingly. Sentence case everywhere
  except the eyebrow labels, which are uppercase.

**Don't**
- "Cutting-edge", "revolutionary", "leverage", "synergy", "seamless", "unlock", "empower",
  "game-changing", "world-class".
- Exclamation marks. Emoji. Rhetorical questions as headings.
- Promise AI as the goal. *"Nobody wakes up wanting AI. They want the WhatsApp answered, the
  quote out before lunch, and the stock number to be right."*

**Headline patterns that are on-brand**: "One team. Every expert." / "What we build for you" /
"How we work" / "Why companies pick us" / "Tell us what's slowing you down".

---

## 10. Company facts (verified — use verbatim)

| Field | Value |
|---|---|
| Name | iTeamExperts |
| Positioning line | One team. Every expert. |
| Descriptor | Consulting, automation and AI systems for companies that would rather fix the work than add another tool. |
| Email | info@iteamexperts.com |
| Phone / WhatsApp | +961 78 763729 |
| Base | Beirut, Lebanon — working across the Gulf and remote |
| Hours | Sun–Fri, 9:00–17:00 |
| Website | iteamexperts.com |

**Service lines (seven, in site order):** Automation & integration · Consultation & business
excellence · Modern, smart websites · Custom CRM · Data analytics · Social media content ·
Lead generation.

**Proof numbers:** 40+ automation and platform projects delivered · 6 weeks typical time from
diagnosis to first live workflow · 24/7 coverage on chat, WhatsApp, email and voice · 1 team
for strategy, build and support under one contract.

**Delivery method:** Diagnose → Quantify → Design → Prove.

**Standard engagement shape:** Week 1–2 business diagnostic · Week 3–6 first workflow live ·
Week 7–14 roll out the rest · Ongoing run and improve.

**Differentiators:** We diagnose before we quote · Strategy and build in one team · Live in
weeks, not quarters · Everything is documented · Built for how business runs here
(WhatsApp-first, Arabic and English) · We stay after launch.
