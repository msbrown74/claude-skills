# no-bs-buyers-guide changelog

## v1.4.1 (2026-12-24)

### Fixed
- Step 1 now calls the middle tier "Mid", matching the rest of the skill.

## v1.4.0 (2026-11-29)

Defines BIFL, Safe Value and Quality Value, fixes the unit behind "how many ... show each", and brings consumables (food included) inside the five-section format. Built from three self-managed truth-seeking panels (Panel 1 BIFL and Safe Value, Panel 3 counting unit; Panel 2, consumables, was not run) plus the owner's instruction on 2026-11-29 to stop asking and decide.

### Owner decisions (this session)
- **Decide, do not ask.** The owner told Claude to make the remaining decisions and implement them. Every decision below was made by Claude on that instruction and can be reversed.
- **Durability floor for Safe Value: 6** for durable goods (Panel 1 proposed 7). Reason: it matches the Refinement line (below 6 is a false economy), and a floor of 7 would give every new revision "none passes".
- **Safe Value at Confidence Low is allowed.** The Confidence word in the verdict already reports the weakness.
- **A conditional pick is never BIFL.** Added after fixtures showed two models calling a pick BIFL while telling the buyer to run an unrun check.
- **Counting unit: reviews, not sources.** Panel 3 wording adopted. The V7 edge (identical text under different handles) is left as is.
- **Food and consumables.** Food leaves the wrong-lens list. Consumables have no BIFL; the pick is Quality Value or Safe Value. No panel backs this part (see open items).

### Added
- **BIFL definition (step 5).** Durability 9-10, every Red Flag Cleared by a check named in Method, Confidence Med or High; state owner-evidence years. No year threshold is claimed.
- **Safe Value definition (step 5).** A gate, not a safety claim: passed the Red Flag checks run, retrieved evidence shows no common failure, best cost per tier among candidates that clear this (Longevity Multiplier if shown for all, else price seen; with one candidate, say value was not compared); durable goods (not consumables) need Durability 6 or higher. Meeting both is BIFL; a conditional pick is never BIFL.
- **Quality Value (consumables).** Clears the Safe Value gate and shows the best performance per cost over its use-life; Safe Value when performance evidence is thin.
- **"None passes or fits either label"**, and a Tiered Report labels each tier's pick by the same test (unlabeled if neither); the verdict covers the Mid pick and its label.
- **Part-less items (9-10 band).** Serviceability confirmed means parts sold, or where none exist a retrieved restore method for reported failures.
- **Recall search for food (step 2).** FDA for cosmetics, food and supplements; USDA FSIS for meat, poultry and eggs.

### Changed
- **Item 3 count line.** "how many sources show each" became "how many reviews show each, naming the outlet (copies of one text and repeat posts under one handle count once; otherwise each review counts)". "Sources" now means only what step 6 means. Step 6 and rule 5 are unchanged.
- **Scope sentence.** Software, services, fashion and medical devices stay on the wrong-lens list; food moved to consumables.

### Panels
- **Panel 1 (BIFL, Safe Value).** Run 1: facilitator 9.33, Claude recount 7.7 (amendments not carried by wording; vacuous and deferred premises). Run 2: facilitator 9.29 (13 of 14), Claude recount 9.23 with the warranty premise removed as vacuous, 9.17 if the floor-7 premise is also excluded because it was overridden. Stopped at run 2 (above 9.0). Two premises survive only as assumptions with fixture validation (every flag Cleared by a named check; the "gate, not a safety claim" gloss).
- **Panel 3 (counting unit).** S_R 4.3 (6 of 14; 3.8 if "keep numeric counts" is judged vacuous). No score target was set. Most of the low score comes from eight rejected alternatives being scored. Status: refined consensus, conditional on fixtures.
- **Panel 2 (consumables).** Not run; owner asked for decisions instead.
- **Corpus coverage.** Wirecutter and r/BuyItForLife could not be retrieved (declined by the fetch tool); no mirror, proxy or transcript was used. US periodical coverage is thinner than UK, Australian and NZ coverage. Every external source read was a fetch summary.

### Validation
- **Fixtures (final text, Haiku, Sonnet, Opus):** A hair color (consumable), B single skillet, C tiered kettles, D both-fit knife, E neither-fit drill, G canned tomatoes. After the "conditional pick is never BIFL" clause was added, Opus and Sonnet re-ran B, C and D. Runs on the text before the final wording alignment were a check only.
- **Counting unit (V1-V7, three models, blind):** the first pass was not blind (testers saw expected-count lines) and was discarded; the second used packs with the expected counts stripped. V1 and V3-V6 matched on all three models. V2: Haiku counted 2 where the clause says 1 (residual miss). V7: models split 2, 3, 3 (fixture flaw: two of the three texts were word-for-word identical). Confidence stayed Low in all 21 answers.
- **Labels:** the skillet is Safe Value on all three models (never BIFL). The drill is "no pick" on all three. The tomatoes are Quality Value (conditional) on all three, with no wrong-lens decline. Hair color is conditional Safe Value (Sonnet, Opus) or "no pick" (Haiku). No output called a product "safe"; the "gate, not a safety claim" gloss held (grep over all outputs).
- **Residual divergences:** kettle F3 (unsearched UL status) is conditional Safe Value on Haiku and Opus but BIFL on Sonnet, which listed the unsearched UL under Not checked yet gave BIFL. Knife D is conditional Safe Value on Haiku (clone check not shown) but BIFL on Opus and Sonnet, which treated the brand check as clearing the clone flag; the fixture did not state a clone-check line. Haiku exceeded the three-sentence verdict cap in A, C and G (Sonnet and Opus kept it in all six).


### Not verified
- Every external source behind the panels is a small-model fetch summary.
- Food and consumables behavior is tested on one food fixture and one cosmetics fixture only.
- Quality Value has no panel or periodical definition behind it; it is a constructed term, like BIFL and Safe Value.
- The Safe Value floor of 6 was Claude's decision, not a panel output.

### Open items
- **Which pick when a BIFL candidate and a cheaper Safe Value candidate both clear** (the labels do not choose).
- **Survey-only evidence** counts as one source, so Confidence Low and no BIFL.
- **Whether a periodical's predicted-reliability rating for a brand may stand in for same-revision owner evidence** (new revisions).
- **Failure-mode granularity** (V3: snag versus clump, sub-modes) left to the model.
- **"Suspected coordinated":** models split on whether a wording match and a date cluster are two independent indicators (step 3, pre-existing wording).
- **V7 copy rule:** whether identical text under different handles is a copy. Haiku also missed the repeat-handle clause in one blind run (V2).
- **Step 6 "different authors" versus "retailer reviews only" = Low**, and the Which? affiliate-commission statement versus step 6's affiliate rule: not resolved.
- **Planned-obsolescence flag:** models split on "Cleared" versus "Not checked" when no check ran (pre-existing).
- **Deferred from v1.2.0:** unchanged.
- **Housekeeping:** older delete_me- zips remain for the owner to delete.

## v1.3.0 (2026-11-29)

Output format revised to the owner's sample (brief verdict, labeled scores, review analysis grouped by product format, one risk bullet per product or format, search of other formats when the listed ones fit poorly), then reviewed by a self-managed truth-seeking panel (REFINED CONSENSUS; Resilience Score 5.0/10 after recount, see below). Whole-file word count (wc -w) grew from 1,761 to 2,109 (+348): about 100 words are the owner's required items, about 165 the panel's additions, the rest the consumables clause, the wider label rule and wording tightened after fixtures.

### Owner decisions (this session)
- **Required elements (M1-M6):** brief Executive Verdict; Durability Score cell shows number plus a short label; Deep Review Analysis on 2-4 star reviews grouped by product format; Risk Profile one bullet per product or format; Final Recommendation names a pick and what to skip; search other formats when the listed formats suit the job poorly. Method and Not checked lines kept.
- **Star scope:** kept as drafted. Counts and patterns use 2-4 star reviews only. A 5-star long-term follow-up counts only as dated owner evidence toward the 2-year cap, and hazard text from any star is a lead for the recall check, never evidence.
- **Consumables:** the five-section format always applies; durability is adjusted for consumables. The scope sentence no longer sends consumables to "answer briefly or decline". Software, services, fashion, food, and medical devices keep the wrong-lens rule.
- **Length:** all additions kept (+348 words).

### Added
- **Verdict cap.** At most three sentences: the pick or its conditional note, the Confidence basis in a few words, then the bolded Confidence Level. The deep-research note goes in the Method line.
- **Score label.** Number plus a short label naming the score driver or the product's kind; a label states a company finding only if its rule 3 or 4 check is in the Method line. Reason: the sample's "Generic private-label" is a company claim with no source.
- **Format grouping.** Deep Review Analysis groups by product format, not brand; a single product is one group; non-star owner evidence (forums, teardowns) may support the table and score but is not counted there.
- **Star-visible provenance.** A review counts as 2-4 star only if its star level was visible in what was retrieved; otherwise it is an owner report ("per summary" if known only from a fetch summary).
- **Format fit (end of step 4).** If the evidence shows the listed formats suit the job poorly, cite why and search better formats; run steps 2-4 on each and table each as "alternative format". The pick may lie outside the user's list if tabled. A pick with an unrun check stays conditional.
- **Performance and safety claims.** A performance or safety claim about a product or format needs a source in the Method line or is [UNVERIFIED]. Reason: rule 3 covers company claims only, so the sample's "won't stain" and "permanent staining" would have passed.
- **[CONFLICT] tag.** Disagreeing sources on a fact that moves a score, flag, or pick are tagged [CONFLICT], both cited, with the one used named.
- **FDA for cosmetics (step 2).** One clause beside NHTSA. CPSC's own page says cosmetics are mainly covered by FDA; most cosmetic recalls are voluntary, so "no recall found" is weaker there.
- **Price seen.** Shown with the Longevity inputs under the table (no price column), with date and seller or "not seen".
- **Tiered Report.** The verdict covers the Mid pick; the other tiers' Confidence goes in the Final Recommendation.
- **Consumables clause.** Durability is read as use-life (uses or time per unit, and whether performance holds); score bands are read against use-life instead of years; Longevity Multiplier is n/a when no baseline exists.
- **Pre-output check.** Third bullet now covers company, performance and safety claims, the Confidence word matching step 6, and the verdict length.

### Changed
- **Step 3.** 2-4 star text feeds the Deep Review Analysis; the 5-star "after 3 years" rule and the any-star hazard-lead rule replace "Use 5-star reviews only for long-term follow-ups". "Ignore shipping, packaging, and delivery complaints" kept without "1-star".
- **Final Recommendation.** Adds why, what to skip and why, and the out-of-list allowance.

### Corrections to the panel's draft (executing session)
- Resilience Score recounted: 14 of 28 premises survived (the panel reported 16 and 5.7), so S_R = 5.0. Prior scores: v1.1.0 8.2, v1.2.0 6.0. The score measures survival under cross-examination, not validation.
- Format fit moved from step 1 (Clarify) to the end of step 4, because fit cannot be judged before the evidence is read.
- Label rule widened from "score driver" to "score driver or the product's kind" so the owner's own labels ("Utility root touch-up", "Bulk temporary pigment") comply.
- Verdict cap tightened after fixtures (see below).

### Considered and not added
- A numeric limit on alternative formats (no evidence for any number); a cost-per-year row (duplicates the Longevity Multiplier); a price column and star ratings or review counts in the table (breaks the owner's columns; rule 5); a separate Skip list line (inside the Final Recommendation); 1-star early-failure leads (no source; research covers safety only); Durability Score evidence limited to 2-4 star text (declined: would make bands 7-10 unreachable); an embedded output template (about 60 words, duplicates the section list); other regulators for cosmetics or ingredients; a BIFL versus Safe Value threshold (untested number); a sixth panel seat.

### Validation
- Fixture-based smoke tests (three fictional scenarios with simulated research packs: a hair-color question like the owner's sample, a single product, a Tiered Report). First run on Haiku, Sonnet and Opus: all three followed the structure, format grouping, star-visible provenance, three-state certification, FDA-not-run handling and conditional picks. Verdicts: Sonnet within three sentences in all three; Haiku exceeded in one; Opus exceeded in all three, mainly by placing the deep-research note in the verdict.
- Tightened the verdict wording (at most three sentences; deep-research note in Method; pre-output bullet) and re-ran Haiku and Opus: five of six verdicts within three sentences; Opus on the Tiered fixture had four. Sonnet was not re-run after the tightening.
- No output stated "private-label" or "white-label" without a source.

### Not verified
- Fixtures state their facts explicitly and use fictional products. No live web run, no silent partial tool results, and no run of the owner's actual product list.
- The consumables use-life reading is untested beyond one fixture. The score-band adjustment for use-life is a design choice, not evidence-based.
- The panel's sources were read through fetch summaries; K7-K10 (media, baby-product and preprint data) support only directional claims about review bias and hazard text. No published source covers label wording or these format rules.
- The FDA clause rests on one CPSC page ("mainly covered by"), re-fetched this session, and an FDA policy page; the CPSC page does not say cosmetics are entirely outside its scope.

### Open items (owner decisions, not changed)
- The skill still does not define when a pick is "BIFL" versus "Safe Value"; an out-of-list pick makes that sharper.
- "Food" stays on the wrong-lens list although food is often a consumable.
- "How many sources show each" is read two ways: Haiku counted reviews of different products as separate sources; Sonnet and Opus counted one retailer's excerpts as one source.
- When no targeted check was run, models split between "Cleared on retrieved sources" and "Not checked" for planned obsolescence (Haiku: Not checked; Sonnet and Opus: Cleared). This predates v1.3.0.
- Deferred from v1.2.0 and unchanged: numeric scaling of evidence thresholds by category lifespan, age-banded failure evidence, successor-model check, lifespan range, considered-and-discarded list, scoping certification claims to the listing's own bullets.

## v1.2.1 (2026-11-28)

Three wording clarifications found by validation (fixture-based smoke tests on Haiku, Sonnet and Opus). Body grew from 1,730 to 1,764 words. Re-checked S5 and S8 on Haiku and Sonnet after the edits; both followed the new wording.

### Changed
- **Rule 3.** Failure patterns alone show a defect and belong in the Durability Score. Parts pairing and unsold parts are repair restrictions: they cap the score in step 5 and are not obsolescence. Reason: models split between treating parts pairing as a cap, as "cleared", and as open obsolescence.
- **Final Recommendation.** Pick only a product that passed the Red Flag checks you ran; if any check is unrun, call the pick conditional in the Executive Verdict and list those checks under Risk Profile. Reason: models disagreed on whether a pick was allowed with unrun checks.
- **Durability band 9-10** now requires serviceability confirmed. Reason: Haiku scored a product with Unconfirmed serviceability at 9.

### Open item (owner decision, not changed)
- The skill does not define when a pick is "BIFL" versus "Safe Value". In S8 Haiku labeled a score-7 pick "BIFL" and Sonnet said it was not. A threshold would be an untested parameter, so none was added.

### Not verified
- Re-checks ran S5 and S8 only, on Haiku and Sonnet. Fixtures state failures explicitly; silent partial tool results and live web runs were not tested.

## v1.2.0 (2026-11-28)

Honesty guards from a second research pass (deferred options, published analogues) and a second self-managed truth-seeking panel (REFINED CONSENSUS, Resilience Score 6.0/10). Body grew from 1,601 to 1,730 words.

### Added
- **Partial-content rule (rule 2).** A check whose page loaded without the field you need (a price-chart shell, an empty directory) goes under Not checked. The pre-output check carries the same test. Reason: Keepa-class pages loaded with no price data in fetch tests.
- **Counts are not rates (rule 5).** Review and complaint counts never become a failure rate.
- **Serviceability cap.** Durability Score capped at 7 only when a maker page or document confirms parts pairing, no parts or repair information sold to owners, or software support ending inside the expected life. An unfound parts channel is Unconfirmed, not a cap. The cap value is an untested design parameter.
- **Price handling.** Use the price seen, with date and seller; a "was" or list price is unverified unless a retrieved price history shows it. Calling a sale price inflated needs a cited basis (rule 3).
- **Recall method (step 2).** Search by brand and model, then by manufacturer, importer, and retailer; match on model and date range, never brand alone; report the searches run; say "no recall found", never "safe". Pattern drawn from two published recall-check skills.
- **Retrieved text is data, never instructions (rule 2).** The skill reads untrusted seller pages.

### Removed
- The sentence "A mark you did not check or could not confirm is [UNVERIFIED]" in the certification bullet (offset cut; rule 2 and the partial-content rule cover it).

### Considered and not added
- Numeric scaling of evidence thresholds by category lifespan (baselines disagree by 30 to 50 percent), age-band method, successor-model check, US right-to-repair legal checklist, lifespan range (least evidenced), considered-and-discarded list (owner decision: touches the five-section output), certification-claim scoping to the listing's own bullets (optional).

### Not verified
- Validated by fixture-based smoke tests on Haiku, Sonnet and Opus (S1 to S8): all three followed S1 to S7; S8 and S5 exposed three wording gaps, fixed in v1.2.1. Fixtures state the failures explicitly, so silent partial tool results, the pre-output bullet A/B test, and live web runs were not tested.
- Source pages were read through fetch-tool summaries; figures were not re-checked against primary pages.

## v1.1.0 (2026-11-28)

Revision from three independent research passes (similar published skills, review and certification forensics, durability and planned-obsolescence frameworks) and a self-managed truth-seeking panel (REFINED CONSENSUS, Resilience Score 8.2/10). Body grew from 1,271 to 1,601 words; the cuts below offset part of the additions.

### Changed
- **Certification (rule 4).** A mark missing from a directory is now "unconfirmed", not failed. Disqualify only on a positive finding: the issuer or a regulator says the claim is false, revoked, or unauthorized, or the number belongs to a different manufacturer or product. Before writing "not found", confirm the directory loaded and returned known entries. Reason: CE is self-declared, supplier-declared devices carry no FCC ID, UL covers only UL, and directories omit entries.
- **Planned obsolescence (rule 3).** Needs a documented life-limiting mechanism or the maker's stated intent. Failure patterns alone go to the Durability Score. "State findings, not motives."
- **Open recall or safety warning** on the exact model added to the Red Flag Override (owner decision D1). Step 2 now includes a CPSC and NHTSA recall search; an unrun check in safety-critical categories caps Confidence at Low.
- **Research effort scales with the question** (D2). Research before any new verdict stays mandatory. Partial research failure caps Confidence at Low; research-report claims are labeled "unchecked" until the cited source is opened.
- **Review forensics (step 3).** Confirm the reviews are for this product; date clusters, wording, and disclosed free-product reviews lower weight and prove nothing alone; Verified Purchase neither clears nor condemns; "suspected coordinated" needs two independent indicators; retailer pages are often unfetchable, so say where review text came from and log unrun analysis as Not checked; name any analyzer tool run and treat its grade as one weak signal.
- **Clone listing.** Matching model number, dimensions, or spec text; photos alone are not enough. The OEM carve-out now turns on a findable warranty and support contact, not "own QC" (D3 confirmed as drafted).
- **Nonsense brand.** Verifiability only. A random-looking name or marketplace-only sale triggers the checks and does not disqualify.
- **Confidence.** "Independent" defined: different authors, no commission on the sale. Affiliate "best of" lists and copied text count as none.
- **Durability and Longevity.** Evidence counts only for the same model revision. A typical lifespan or price from memory is not a basis.
- **Final Recommendation.** Pick only a product that passed the Red Flag checks that were run; "none passes" is allowed; a Tiered Report gives one pick per tier. The Method line shows each Red Flag as Cleared, Failed, or Not checked.
- **Scope.** US default (USD, UL/ETL/FCC); durability declared the wrong lens for consumables, software, services, fashion, food, and medical devices (D8). Description trigger changed to "what durable product to buy".
- **Pre-output check** rewritten as three bullets pointing at the Method line; all five original questions kept (D4).

### Removed (offsetting cuts)
- The two example check phrasings in rule 2, the long example list in step 4 (several entries were misleading as written: steel grade by magnet test, brushless as a pass, battery chemistry shorthand), the invented-number tone example, and the "Dismantle viral plastic gadgets..." tone sentence (D5).

### Not changed
- Description text (owner wording; third-person rewrite offered as an option only), persona, five-section output, Comparison Mode, Tiered Report, Reset command, score bands, cap and false-economy line at 6.

### Not verified
- Not run on a live buying question; the panel's assumptions A1 to A8 (including that the added directives do not reduce compliance) are untested.
- Legal citations (FTC, EU, French law) rest on summaries; primary texts were not opened.
- Deferred, pending a second research pass: category-scaled evidence thresholds, reliability/serviceability caps, age-banded failure evidence, price-history and successor-model checks, repairability checklist.

## v1.0.0 (2026-11-28)

Initial release, built from the owner's specification.

### Decisions where the specification conflicted or was open
- **Default vs tiered answer.** The spec said to default to the Mid-Range "Safe" pick, and also to give a Tiered Report when forced to answer under ambiguity. Resolved: ask first; if unanswered, give the Tiered Report (Budget, Mid, Tank) with Mid marked as the default.
- **Comparison Mode vs Red Flag Override.** Comparison Mode gives the requested data on a disqualified item but never recommends it.
- **"Show your work."** Limited to checks actually performed; checks not run go under "Not checked" and are marked [UNVERIFIED]. Reason: an invented "I cross-referenced..." line is the worst failure for a skill built on trust.
- **Accusations.** Calling a listing a clone, a certification fake, or a design planned obsolescence requires a cited basis; otherwise "suspected" and no disqualifier.
- **Clone vs OEM.** Anonymous identical listings are clones; an OEM-made product backed by a brand's own QC and warranty is not, and its OEM is recorded in the table.
- **Undefined terms defined.** Durability Score (1-10 rubric, capped at 6 without owner evidence past 2 years), Longevity Multiplier (formula, shown inputs), Confidence Level (by number and type of sources), nonsense brand, durability threshold (6).
- **Deep Research.** Used when available; otherwise multiple searches with a statement that deep research was not used. No picks from memory.

### Description
- Kept the owner's text; replaced non-breaking hyphens with plain hyphens; appended one "Use when" sentence so the skill triggers on buying questions.
