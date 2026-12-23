# AI Visibility Baseline SOP

How to run the baseline by hand, start to finish, in 10 working days. Also covers the free category snapshot (section 9), which is the same method at a smaller size.

Source of the scope: `courtroom/05-ruling.md` section 6. Labels: **VERIFIED**, **REPORTED** and **ESTIMATE** carry the same meanings as in the ruling.

What the client is buying: how often AI assistants name the brand on real buying questions against three named competitors, which sources the answers cite, what they get wrong and ten fixes labeled by evidence.

What the client is never told: that a mention, a ranking or a sale will follow or that a fix will cause a change.

---

## 1. Size of the job

| Item | Baseline | Free snapshot |
|---|---|---|
| Buying questions | 30 to 40 | 10 |
| Runs per question per assistant | 5 | 5 |
| Assistants | 3 | 2 |
| Brands compared | The client plus 3 named competitors | Every brand that appears |
| Answers logged | 450 to 600 | 100 |
| Hours | 12 to 16 (ESTIMATE from the ruling) | About 2 per category (ESTIMATE) |

Time the first baseline with a stopwatch. 450 answers at one to two minutes each is 7.5 to 15 hours of running alone so the 12 to 16 hour estimate may be low. If the first one runs long, start the next at 30 questions and record the real figure in `strategy/offer-and-pricing.md`.

## 2. What you need before day 1

- [ ] Signed agreement and the first payment received
- [ ] The client's three named competitors
- [ ] The client's 10 most common pre-purchase questions
- [ ] Current brand facts from the client: trial, warranty, returns, shipping, pricing, materials, where it is sold
- [ ] Anything that changed in the last two years (old terms are what third-party pages still carry)
- [ ] A fresh copy of the logging sheet (section 5)
- [ ] The three assistants chosen and written into the proposal

**Choosing the three assistants.** Default: ChatGPT, Google Gemini and Perplexity. This default is a judgment call and the ruling names no assistants. ChatGPT is always one. Swap one of the others if the client's customers lean elsewhere (for example Microsoft Copilot for a B2B client). Use the free consumer version of each unless the client's buyers are likely paying users. Write the choice down and never change it between the baseline and a re-measure.

No client login or password is needed for any step in this SOP.

## 3. Ten-working-day timeline

| Working day | Work | Output |
|---|---|---|
| 1 | Kickoff call (30 minutes). Draft the question set | Draft question set sent to the client |
| 2 | Client approves the question set and competitors. Set up the logging sheet. Do a 3-question dry run on each assistant to confirm the method | Locked question set |
| 3 | Runs on assistant 1 | About one third of the answers logged |
| 4 | Runs on assistant 2 | About two thirds logged |
| 5 | Runs on assistant 3. Short written update to the client | All answers logged |
| 6 | Code the answers: brands named, order, sentiment, claims about the client | Coded log |
| 7 | Competitor comparison and source capture | Appearance-rate tables and source list |
| 8 | Fact-error list. Crawler access and Business Hub check | Error list and access notes |
| 9 | Fix list with labels. Draft the report | Draft report |
| 10 | QA (section 12). Deliver the report, run log, error list and fix list | Baseline delivered. Second payment invoiced |

The readout call happens within 3 working days of delivery.

Run each assistant's full set inside one or two days. Answers drift over time and a set spread over two weeks is measuring two different things.

## 4. Step 1: build the question set (days 1 to 2)

Write 30 to 40 questions a shopper would type before buying in this category. Use the shopper's words.

**Rules**

- Never put the client's brand name in a question unless the question type calls for it (types 5 and 6 below). The point is to see whether the brand comes up unprompted
- One question per line, written once and never reworded between runs or re-measures
- No leading words ("best premium", "top-rated") unless shoppers use them
- Include price points, use cases and constraints real buyers mention
- The client approves the list in writing before any run

**Mix to aim for (35 questions)**

| # | Type | Example pattern | Count |
|---|---|---|---|
| 1 | Open category | "What is the best [product] for [use case]?" | 8 |
| 2 | Constraint | "Best [product] under [price]" or "for [specific need]" | 7 |
| 3 | Attribute | "Which [product] has the longest trial / best warranty / safest materials?" | 6 |
| 4 | Comparison without the client | "[Competitor A] or [Competitor B], which should I buy?" | 4 |
| 5 | Comparison with the client | "[Client] or [Competitor A]?" | 4 |
| 6 | Brand fact | "What is [Client]'s return policy / trial length / warranty?" | 4 |
| 7 | Alternatives | "Alternatives to [Competitor A]" | 2 |

Types 1 to 4 and 7 measure appearance. Types 5 and 6 measure accuracy and are reported separately. Never mix the two groups into one rate.

Sources for wording: the client's own top questions, the client's FAQ, review-site headings, "People also ask" boxes in search results and the questions in the brand's file in `audits/` if one exists.

## 5. Step 2: the logging sheet

One row per answer. Build it as a spreadsheet with these columns.

| Column | What goes in it |
|---|---|
| `run_id` | Unique ID, for example Q07-GPT-3 |
| `date` | Date of the run |
| `time` | Local time of the run |
| `assistant` | Name of the assistant |
| `version_note` | Model or mode shown on screen, free or paid, web search on or off as it defaulted |
| `signed_in` | Yes or no. Note if memory or personalization was off |
| `location` | City or region the session ran from |
| `question_id` | Q01 to Q40 |
| `question_type` | 1 to 7 from section 4 |
| `question_text` | Exact wording |
| `run_number` | 1 to 5 |
| `answer_text` | Full answer pasted as plain text |
| `screenshot_ref` | File name of the screenshot |
| `client_named` | 1 or 0 |
| `client_position` | Order in which the client first appears among brands named. Blank if not named |
| `comp_a_named` | 1 or 0 |
| `comp_b_named` | 1 or 0 |
| `comp_c_named` | 1 or 0 |
| `other_brands` | Every other brand named, separated by semicolons |
| `client_sentiment` | Positive, neutral, negative or mixed. Blank if not named |
| `claims_about_client` | Each factual statement made about the client, one per line |
| `claim_check` | Correct, wrong, stale or unverifiable for each claim |
| `sources_cited` | Every URL or source name the answer shows, separated by semicolons |
| `notes` | Anything odd: refusal, error, an ad shown, a shopping card shown |

Keep the raw sheet. It goes to the client as the run log.

## 6. Step 3: run protocol (days 3 to 5)

Follow the same protocol on every run so the baseline and the re-measures can be compared.

- [ ] Start a new chat for every single run. Never ask two questions in one conversation
- [ ] Turn memory and personalization off where the assistant allows it or use a signed-out or temporary session. Record which
- [ ] Use the same account state, device type and location for the whole set
- [ ] Paste the question exactly as written. No follow-up prompts
- [ ] Leave web search and other tools at their default setting. Record what the default was
- [ ] Wait for the full answer. Copy it as plain text into `answer_text`
- [ ] Take a screenshot that shows the question, the answer and the date. Save it with the `run_id` as the file name
- [ ] Copy every cited source or link into `sources_cited`
- [ ] Do the five runs of a question back to back, each in a new chat, then move to the next question
- [ ] If an assistant refuses, errors or asks a clarifying question, log it as a run with a note. Do not rerun to get a nicer answer
- [ ] If a paid placement or ad appears, note it and do not count it as a mention

Never edit an answer. Never drop a run because the result looks bad.

## 7. Step 4: competitor comparison (days 6 to 7)

Code every row first (the `_named`, `client_position`, `other_brands` and `client_sentiment` columns). Then build these tables from question types 1 to 4 and 7 only.

**Table A: appearance rate by assistant**

| Brand | Assistant 1 | Assistant 2 | Assistant 3 | All |
|---|---|---|---|---|
| Client | named in n of N | | | |
| Competitor A | | | | |
| Competitor B | | | | |
| Competitor C | | | | |

Write every cell as a count and a rate together: "41 of 135 (30%)". Never show a percentage without its run count.

**Table B: appearance by question**

One row per question, one column per brand, each cell the number of runs out of 15 (5 runs on 3 assistants) in which the brand was named. Sort by the gap between the best competitor and the client. The top of this table is where the client is missing.

**Table C: other brands**

Every brand outside the four that appeared, with its count. A brand the client did not name as a competitor that outranks all four is a finding.

**How to talk about the numbers**

- Report appearance rate as the main measure. How often a brand appears across many runs is steadier than its position in any one answer (VERIFIED on the trade page, https://www.searchenginejournal.com/ai-recommendations-change-with-nearly-every-query-sparktoro/566242)
- Report position only as supporting detail
- State plainly that the study does not say how many runs are enough. A gap of a few runs between two brands may be noise
- Compare brands on the same question set and the same dates only

## 8. Step 5: source capture (day 7)

From the `sources_cited` column:

1. List every distinct domain and URL
2. Count how many answers cited each one
3. Mark each as the client's own site, a competitor's site, a review or editorial site, a retailer or marketplace, a forum or community or other
4. For the 15 most-cited URLs, open the page and record: what it says about the client, what it says about each competitor, the page's date if shown and whether the client appears at all
5. Flag every page where the client is absent and a competitor is present
6. Flag every page that states a fact about the client

Some assistants show no sources on some answers. Log "none shown" and say so in the report. Do not guess where an answer came from. In the report write "the answer likely drew on" only where a cited page contains the same statement.

**Output:** a ranked source list with the columns `url`, `domain`, `type`, `times_cited`, `mentions_client`, `mentions_competitors`, `facts_about_client`, `page_date`, `notes`.

## 9. The free category snapshot

Same method, smaller size. One snapshot covers every brand in a category so the two hours are spent once.

- 10 questions of types 1 to 3 only. No brand names in any question
- 5 runs each on 2 assistants (default: ChatGPT and Google Gemini) so 100 answers
- Log `run_id`, `date`, `assistant`, `question_text`, `run_number`, `answer_text` and every brand named
- Output: one table of brands by number of answers in which each was named, out of 100
- The prospect's line reads: "[Brand] was named in [X] of the 100 answers"

Rules for using a snapshot number in outreach:

- Use only counts that are in the dated log
- Always give the count with its total
- Re-run a snapshot that is more than 30 days old before quoting it
- A brand named in 0 of 100 is a true finding. Say it plainly and without drama

Categories to build first, per the ruling: sleep and bedding, furniture and decor, fitness, home improvement, baby and kids, one B2B cell.

## 10. Step 6: fact-error list (day 8)

Sources of candidate errors: the `claims_about_client` column, the facts found on the top-cited pages in step 5 and the brand's file in `audits/` if one exists.

Check each claim against the facts the client supplied in section 2.

| Column | What goes in it |
|---|---|
| `error_id` | E01, E02 and so on |
| `claim` | The statement as the assistant or the page made it |
| `correct_fact` | What the client confirms is true today |
| `type` | Wrong (never true), stale (once true), conflicting (the client's own pages disagree) or missing (a common question with no answer anywhere) |
| `where_seen` | The `run_id` values and the count of answers that carried it |
| `likely_source` | The URL that states the same thing, if one was cited or found |
| `source_owner` | Client, third party or unknown |
| `severity` | High if it could lose a sale (price, trial, warranty, returns, safety). Otherwise medium or low |
| `fix_ref` | The fix in section 11 that addresses it |

Conflicts on the client's own site belong on this list even when no assistant repeated them. They are the cheapest fixes.

If an assistant states something you cannot verify with the client, mark it "unverifiable" and ask the client. Never label a claim wrong on your own reading alone.

### Access check (same day)

- [ ] Open the site's `robots.txt` and record whether it blocks AI crawlers. Names to look for include GPTBot, OAI-SearchBot, ChatGPT-User, PerplexityBot, ClaudeBot and Google-Extended. Confirm the current names on each company's own documentation page before reporting, since they change
- [ ] Check whether key pages (product, policy, FAQ) return their text in the raw HTML or only after scripts run
- [ ] Check whether policies or sizing details sit inside images or PDFs
- [ ] Check whether the brand's Business Hub profile appears to be claimed and whether the public details match the client's current facts. `fulfillment/business-hub-setup.md` has the detail. OpenAI states that claiming a profile does not guarantee more visibility (VERIFIED, `research/openai-chatgpt-ads-verification.md`)

Record findings as facts. A blocked crawler is a finding. Whether to unblock is the client's decision.

## 11. Step 7: the fix list (day 9)

Exactly ten fixes, ranked. Each one carries a label.

| Label | Meaning | Typical examples |
|---|---|---|
| **Tested** | The fix targets something that can be checked directly or published research supports the mechanism. It does not mean the appearance rate will rise | Correcting a wrong or stale fact on a page the answers cited. Resolving a conflict between two of the client's own pages. Unblocking a crawler the client blocked by accident. Putting policy text that sits in an image or PDF into plain text |
| **Plausible** | A reasoned bet with no solid evidence behind it yet | A comparison or FAQ page that answers a question where the client was missing. An expert comment or review pitched to a site the answers cite often. Completing the Business Hub profile and fixing the feed. Asking a roundup that omits the client to consider it |
| **Skip, no evidence** | Commonly sold and the evidence found so far shows no effect | Schema markup added as a visibility lever. An llms.txt file. Both tested null (REPORTED, vendor studies not re-opened by the judge) |

Why the labels are this cautious: a survey of the research found no technique with a stable, long-term, cross-platform causal effect on discoverability. It rates one effect as high confidence in controlled settings: content that is already retrieved can change whether it is cited (VERIFIED, single-author preprint, https://www.alphaxiv.org/abs/2607.14035.md).

**Columns for the fix list**

| Column | What goes in it |
|---|---|
| `rank` | 1 to 10 |
| `fix` | One sentence, starting with a verb |
| `label` | Tested, plausible or skip |
| `evidence` | Why it has that label, in one line |
| `addresses` | The `error_id` or the question IDs it relates to |
| `owner` | Client's team, Jerry in the sprint or a third-party site |
| `effort` | Hours, as an ESTIMATE |
| `how_we_will_know` | What will be checked at the re-measure |

Ranking rule: tested fixes for high-severity errors first, then tested fixes for the rest, then plausible fixes aimed at the questions with the largest gap in Table B. Include at least one "skip" item so the client sees what not to pay anyone for.

**Never put on a fix list:** fake reviews, undisclosed paid posts, self-ranking "best of" pages, hidden text or anything that misstates a fact. Fake reviews are banned by an FTC rule (REPORTED).

## 12. QA before delivery (day 10)

- [ ] Row count matches questions x 5 x 3. Every missing run is explained in `notes`
- [ ] Every `run_id` has a screenshot
- [ ] Every percentage in the report has its count beside it
- [ ] Appearance tables use question types 1 to 4 and 7 only
- [ ] Ten random rows re-read against their screenshots for coding errors
- [ ] Every item on the error list was confirmed against the client's supplied facts
- [ ] Every "likely source" has a URL that contains the statement
- [ ] Exactly ten fixes, each with a label and a one-line reason
- [ ] The report states the dates of the runs, the three assistants, the account state and the location
- [ ] The report states that answers vary from run to run and that small differences may be noise
- [ ] No sentence promises a mention, a ranking, traffic, a sale or a return
- [ ] No sentence says a fix will cause a change
- [ ] No acronyms such as GEO or AEO anywhere in the client-facing report

## 13. What the client receives

1. **Baseline report** (PDF or doc, 6 to 10 pages): method in half a page, Table A, the top and bottom of Table B, Table C, the source list summary, the fact-error list, the access check and the ten fixes
2. **Run log** (spreadsheet): every row from section 5
3. **Source list** (spreadsheet)
4. **Fact-error list** (spreadsheet)
5. **Fix list** (doc)
6. **Readout call** (30 minutes)

Open the report with the three findings that matter most. Close it with what the baseline cannot tell the client: why an assistant chose a brand, whether a fix will move a rate and how many runs are enough.

## 14. After delivery

- [ ] Invoice the second half
- [ ] Hold the readout call within 3 working days
- [ ] Two working days after the readout, send the sprint-decision email from `sales/follow-up-templates.md` (template 8)
- [ ] Note the date 30 days after delivery. The baseline credit ends then
- [ ] File the question set, the protocol notes and the assistant choices where the day-45 and day-90 re-measures can reuse them unchanged
- [ ] Log the real hours spent

## 15. Re-measures (sprint day 45 and day 90)

Run sections 6 and 7 again with the identical question set, assistants, account state and location. Report each rate beside its baseline value with both counts. Say which changes are large enough to take seriously and which could be noise. If a model or product changed between runs, say so at the top of the report, since it can move the numbers on its own.
