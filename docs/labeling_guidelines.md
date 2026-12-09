# ChipWatch AI: Headline Labeling Guidelines

**Version:** 1.4 (December 2026) — frozen for evaluation  
**Purpose:** Establish consistent manual labeling rules for evaluating keyword-based classification and training a machine learning model to identify semiconductor supply disruption signals.

---

## 1. Core Classification Question

For each headline, answer:

**Does this headline report a real event, formally announced action, or credible developing threat relevant to semiconductor manufacturing, equipment availability, supplier operations, or logistics?**

Label using the **headline only**. Do not open the full article, and do not treat the search query that retrieved the article as evidence.

Headline classification is not independent verification of the underlying event. Article-level source verification occurs separately (Section 9).

## 2. Primary Classification Labels

Each headline receives exactly one primary label.

| Label | Definition |
|---|---|
| **Manufacturing** | Actual or credible potential interruptions to semiconductor fabrication, assembly, packaging, testing, or manufacturing operations |
| **Geopolitical** | Government or geopolitical actions affecting semiconductor trade, equipment access, exports, imports, or relevant supply operations |
| **Logistics** | Transportation, shipping, port, border, or distribution disruptions relevant to semiconductor supply |
| **Financial** | Financial distress that directly threatens semiconductor supplier operations or delivery obligations |
| **Not a disruption** | Headlines without a specific disruption, credible supply threat, or relevant disruption lifecycle development |
| **Unclear** | Headline lacks sufficient information for a defensible classification |

**Unclear is an abstention label, not a model training class.** Exclude Unclear headlines from training and evaluation. Use Unclear only when the rules below genuinely cannot decide a headline, for example when a headline names a semiconductor crisis but not its type ("The Nexperia chip crisis: What you need to know").

**The label describes the topic of the event, not whether the news is good or bad.** A lifted restriction is still Geopolitical; its direction is captured by its event status (Section 3).

## 3. Event Status

| Status | Definition |
|---|---|
| **Active** | Reported disruption currently affecting operations |
| **Announced** | Specific future restriction or action formally announced or scheduled |
| **Potential** | Credible developing threat without established operational interruption (see below) |
| **Recovery** | Operations improving after an earlier disruption, but not fully restored |
| **Resolved** | A previously reported disruption or restriction has ended or been eased |
| **None** | No relevant disruption event or lifecycle update |
| **Unclear** | Insufficient information to determine status |

**Definition of Potential.** A headline qualifies as Potential when either:

1. it names a specific company, facility, or region **and** describes a concrete official action or warning (an evacuation order, a storm warning, a production precaution); or
2. it names a hazard or disruption that **has already occurred** (an earthquake, a war, a power outage, a strike underway, a completed strike vote) **and** states an expected or threatened effect on semiconductor supply ("threatens chip supply," "instability expected," "faces shutdown," "risks the semiconductor industry").

Speculation, analyst predictions, and questions do not qualify. Industry "fears" or "concerns" qualify only when tied to a named event that has already occurred and a stated semiconductor impact.

**Event status is a descriptive annotation, not a prediction target.** Models are trained and evaluated on `label` only.

**Label and status pairing:**

| If label is... | Then event_status is... |
|---|---|
| Not a disruption | None |
| Manufacturing, Geopolitical, Logistics, or Financial | Active, Announced, Potential, Recovery, or Resolved |
| Unclear | Unclear |

Event status reflects the headline's claim, not independently verified operational status. Unconfirmed reports ("Market Chatter," "report says") are labeled by what they claim.

## 4. Decision Rules

**Rule 1 — Stock prices and analyst ratings are not disruptions.**  
"Samsung and SK hynix shares fall sharply" → Not a disruption / None. Analyst price targets and buy/sell ratings are covered by this rule.

**Rule 2 — Earnings, forecasts, market conditions, and shortages without a stated cause are not disruptions.**  
"Analysts forecast memory shortage through 2028" → Not a disruption / None.  
A shortage is labeled by its stated cause: "Fab fire worsens memory shortage" → Manufacturing / Active. If no disruptive cause is named, or the cause is demand, label Not a disruption / None. Vague causes ("turmoil") are not stated causes. Market research reports and growth forecasts are Not a disruption.

**Rule 3 — Negation matters.**  
"TSMC avoids factory shutdown after power grid recovery" → Not a disruption / None (see also Rule 14).

**Rule 4 — Distinguish speculation from credible threats.**  
"Will sanctions affect ASML?" → Not a disruption / None.  
"Typhoon warning prompts fabs to prepare emergency operations" → Manufacturing / Potential.  
A question about downstream consequences does not cancel a disruption stated as fact: "A major image sensor hub is still stalled after earthquake in Japan. Could cameras be delayed?" → Manufacturing / Active.

**Rule 5 — Only decided actions count; plans, proposals, and commentary do not.**  
A government action counts once it is decided: "US announces chip equipment export controls effective next month" → Geopolitical / Announced.

| Wording | Meaning | Label |
|---|---|---|
| weighs, considers, plans, mulls, explores, under review, proposes, drafts, negotiates | Not yet decided | Not a disruption / None |
| announces, will impose, to levy, imposes, bans, lifts | Decided | Geopolitical (status by timing) |

Formal government proposals that still require approval are not yet decided: "European Commission proposes Russia sanctions reprieve for dealings with Chinese chips firm" → Not a disruption / None.  
Opinion pieces, policy essays, and analysis of past actions are not announcements: "Strengthening America's AI Chip Export Controls" → Not a disruption / None; "U.S. Sanctions Backfire: China Equipment Exposure Now 34%" → Not a disruption / None.  
Exception: commentary about a **real disruptive event that has already occurred**, with a stated semiconductor effect, is labeled by that event: "The Kumamoto Earthquake Is a Stress Test for the Global Semiconductor Supply Chain" → Manufacturing / Potential.

**Rule 6 — Recovery headlines retain their category.**  
"TSMC resumes fabrication operations after earthquake" → Manufacturing / Recovery.  
Partial restoration ("near-normal," "gradually resuming," "partially restored") → Recovery.  
Full restoration ("back to full operation," "fully restored," "back to normal") → Resolved: "Sony's sensor factory is back to full operation after major earthquake" → Manufacturing / Resolved.

**Rule 7 — Removed, lifted, or eased restrictions are Resolved.**  
When a government action removes, lifts, or eases a restriction, label the topic (usually Geopolitical) with status Resolved. This includes partial easing ("relaxes," "eases," "loosens," "narrows," exemptions).  
"US relaxes export controls on advanced chips and drones for UAE" → Geopolitical / Resolved.  
Recovery is reserved for physical operations (Rule 6), not policy changes. Record "risk-reducing" in notes.

**Rule 8 — Drills and simulations are not disruptions.**  
"Semiconductor industrial park conducts earthquake drill" → Not a disruption / None.

**Rule 9 — Choose the stated root cause when categories overlap.**  
"New export controls delay semiconductor equipment shipments" → Geopolitical, with Logistics noted as secondary. Only a cause stated in the headline counts: "Strait of Hormuz disruption threatens chip supply" → Logistics (no war or blockade named). Use Unclear if the primary category cannot reasonably be established.

**Rule 10 — The semiconductor link must be stated in the headline.**  
"Port strike delays vehicle shipments" → Not a disruption / None.  
Vague terms ("critical supplies," "supply shock," "industrial tech parks," "factory hubs," "equipment") do not establish a link. A chip-heavy location (Phoenix, Hsinchu, Taiwan) is not a stated link.  
Naming a company whose business is entirely or primarily semiconductors (TSMC, ASML, SK hynix, Micron, Amkor, Wolfspeed, Kioxia) counts as a stated link. Diversified companies (Samsung, Sony, Foxconn, Toyota) require explicit chip wording ("chip plant," "semiconductor," "memory," "image sensor").  
"Vietnam power cuts hit Samsung, Foxconn, Canon factory hubs" → Not a disruption / None.

**Rule 11 — Financial distress must credibly threaten operations.**  
Bankruptcy filings (including Chapter 11), operationally significant defaults, and liquidity crises → Financial. Exclude ordinary debt refinancing, stock declines, routine earnings weakness, and funding received after distress ("Post-bankruptcy, Wolfspeed receives $700M tax refund" → Not a disruption / None).

**Rule 12 — Company mentions do not prove exposure.**  
Naming a monitored company does not make a headline a disruption: "Samsung, SK Hynix bonus windfall puts 200,000 buyers on the sidelines for Seoul's prime districts" → Not a disruption / None.

**Rule 13 — Label the event, not the company; downstream effects are not chip disruptions.**  
Disruptions at semiconductor companies outside the six monitored companies are labeled the same way: "Sony halts Kumamoto chip plant operations after Japan earthquake" → Manufacturing / Active.  
Confirm the facility makes semiconductors or chip equipment: "Snyder of Berlin plant to close" (snack food) → Not a disruption / None.  
A chip **buyer** halted by a shortage (car plants, electronics assemblers) is a downstream effect, labeled by the shortage's stated cause (Rule 2): "Honda halts production at Mexico plant over chip shortage" → Not a disruption / None.

**Rule 14 — Physical incidents and hazards at chip facilities.**  
A physical incident at a chip facility (fire, explosion, contamination, accident) → Manufacturing / Active, unless the headline states production or operations were unaffected. Injuries are not production: "no injuries reported" does not change the label.  
Official precautions after a hazard (evacuations, inspections, suspended operations pending checks), with no damage reported → Manufacturing / Potential: "Quake spares TSMC Kumamoto as Japan evacuates staff and inspects plants."  
No impact and no ongoing precautions → Not a disruption / None: "TSMC plant suffers 90% voltage drop – production unaffected says firm."  
When a hazard leaves one named facility's status uncertain, the uncertain facility decides: "TEL and Rapidus unharmed, spotlight turns to Kioxia Kitakami fabs" → Manufacturing / Potential.

**Rule 15 — Planned closures and capacity cuts at chip facilities are Manufacturing.**  
"Wolfspeed closing chip-making plant at Durham campus" → Manufacturing / Announced (Active once in effect). If financial distress is the stated cause → Financial. Expansions, new fabs, and investments → Not a disruption. Layoffs alone, without a closure or production cut → Not a disruption.

**Rule 16 — Cyber incidents are labeled by their operational effect.**  
Hacking, espionage, or data theft without a reported operational impact → Not a disruption / None: "Chinese hackers target Taiwan's semiconductor sector with custom backdoors." A cyberattack that halts production → Manufacturing; one that disrupts shipping → Logistics.

**Rule 17 — Labor actions at chip facilities.**

| Stage | Example | Label / Status |
|---|---|---|
| Planned or considered | "Micron Taiwan union plans strike" | Not a disruption / None |
| Vote completed or strike underway, with a stated threat | "Micron faces plant shutdowns as union votes to strike" | Manufacturing / Potential |
| Formally scheduled with a date | "Micron Taoyuan union announces Oct. 22 solidarity strike" | Manufacturing / Announced |
| Halting production | "Strike halts DRAM production" | Manufacturing / Active |
| Averted | "Bonus deal helps Samsung avoid a major strike" | Not a disruption / None |

Strikes by transport workers (truckers, port workers) affecting chips → Logistics.

## 5. Sampling

Disruption headlines are rare in ordinary company news. The labeling set therefore combines:

| Source | How headlines are gathered | Purpose |
|---|---|---|
| **Ordinary sample** | Each monitored company's standard news query | Represents typical news the dashboard sees |
| **Enriched sample** | Targeted queries likely to return disruption headlines (e.g., `chip export controls`, `semiconductor fab fire`) | Provides enough examples of each disruption category |

**Reporting rule:** metrics measured on the combined set show how well the rules or model **distinguish** disruption headlines from ordinary ones. They do **not** represent real-world flag accuracy. State the sampling method alongside every metric.

Enriched queries can return off-topic results (for example, `chip plant shutdown` returned a snack food plant). Keep these and label them normally.

## 6. Duplicate Event Handling

- Assign the same `event_group_id` to headlines describing the same incident, even if their labels or statuses differ.
- Leave `event_group_id` blank for headlines with no related coverage.
- Separate incidents get separate groups (e.g., a company's plant closure and its later bankruptcy).
- When unsure whether two headlines share an incident, group them: over-grouping costs little, while ungrouped near-duplicates can leak between training and test data.
- Keep each event group entirely within training or testing.

## 7. Labeling Dataset

| Column | Filled by | Required? | Purpose |
|---|---|---|---|
| headline_id | Script | Yes | Unique headline identifier |
| title | Script | Yes | Original headline (never edited, except repairing lost characters) |
| source | Script | Yes | Publisher |
| published_at | Script | Yes | Publication date |
| search_company | Script | Yes | Company or query that retrieved the article |
| sample_source | Script | Yes | `ordinary` or `enriched` |
| label | Reviewer | Yes | Primary event category |
| event_status | Reviewer | Yes | Event lifecycle status |
| event_group_id | Reviewer | For related coverage | Groups headlines describing the same incident |
| notes | Reviewer | For hard cases | `HARD (Rule N): reason` |
| mentioned_companies | Reviewer | Optional | Only when evaluating the company matcher |

**Do not look at keyword-rule predictions while creating ground-truth labels.**

**Technical notes:** read label files with `keep_default_na=False` (pandas otherwise reads the status "None" as missing). Save from Excel only as **CSV UTF-8**; plain CSV loses apostrophes and non-English characters.

## 8. Labeling Quality Assurance

### Pilot and consistency checks

1. Label a 30–50 headline pilot; document hard cases; refine rules.
2. Re-label a random sample without seeing original labels; review disagreements.
3. After full labeling, re-label a mixed sample of disruption and ordinary headlines (mixed so the reviewer cannot tell which is which).
4. Write every rule decision into these guidelines before evaluation, and freeze the version.

### Machine Learning Evaluation

- Train and evaluate on `label` only; exclude Unclear.
- Report results primarily as **binary** (disruption vs. not a disruption). Report per-category results only for categories with enough examples.
- Prevent event-group overlap between training and testing.
- Compare against a simple baseline and the keyword rules.
- Measure precision, recall, F1-score, and a confusion matrix; state the sampling method with every metric.

## 9. Classification vs. Event Verification

**Headline classification:** what a headline appears to report.  
**Event verification:** reviews article content, company disclosures, and supporting sources; records which companies are actually affected; resolves conflicting reports within an event group.  
**Disruption prioritization:** evaluates evidence, severity, relevance, and uncertainty.

A Manufacturing classification does not establish that a shutdown has been independently verified.

## 10. Labeling Results

| Measure | Result |
|---|---|
| Headlines labeled | 201 (102 ordinary, 99 enriched) |
| Disruption labels | 33 (Manufacturing 22, Geopolitical 7, Logistics 3, Financial 1) |
| Not a disruption | 167 |
| Unclear | 1 |
| Disruption rate, ordinary sample | 2 of 102 (about 2%) |
| Disruption rate, enriched sample | 31 of 99 |
| Event groups | 16 groups covering 50 headlines |

**Consistency checks (headlines re-labeled blind):**

| Check | Sample | Label agreement | Status agreement |
|---|---|---|---|
| Pilot | 10 headlines (all Not a disruption) | 10/10 | 10/10 |
| Final | 12 headlines (7 disruption, 5 ordinary, shuffled) | 10/12 | 7/12 |

**Final check findings.** All five disagreements resolved in favor of the original label, and all five moved toward a more severe label on re-labeling (None → Potential, Potential → Active, Announced → Active). Each involved a rule decided during labeling but not yet written down (undecided-wording list, Rules 14–16, the widened Potential definition). These rules were added in v1.4. Status agreement is lower than label agreement, as expected for the more subjective column; status is not a training target.

**Data note:** some curly quotes, dashes, and non-English publisher names were lost during spreadsheet editing. Apostrophes were repaired by script. Publisher names are not used in labeling or classification.

## 11. Change Log

- **1.0 (October 2026):** Initial guidelines.
- **1.1 (October 2026):** Added event statuses, credible threats, recovery tracking, financial criteria, event groups, company attribution, and evaluation controls.
- **1.2 (October 2026):** Added sampling section and `sample_source`; label as topic, status as direction; status as annotation only; Rule 7 fixed to Resolved; Potential defined; optional columns.
- **1.3 (October 2026):** Updated after the 40-headline pilot: removed `affected_company`; clarified Rules 1, 2, 5, and 10; added Rules 13 and 14; pairing table; notes convention; pilot results.
- **1.4 (December 2026):** Updated after full labeling and the final consistency check. Widened Potential (occurred hazards with stated threatened effects; fears tied to named events). Rule 4: downstream questions don't cancel stated disruptions. Rule 5: decided vs. undecided wording table, government proposals, commentary about real events. Rule 6: full restoration is Resolved. Rule 7: partial easing is Resolved. Rule 9: only stated causes count. Rule 10: dedicated vs. diversified company names; locations are not links. Rule 11: post-distress funding. Rule 13: downstream buyers. Rule 14: physical incidents, injuries vs. production, uncertain facilities. Added Rule 15 (closures), Rule 16 (cyber), Rule 17 (labor actions). Binary-first evaluation. Labeling results and both consistency checks recorded. Guidelines frozen for evaluation.
