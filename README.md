# 📄 Download the full article — PDF

[![Download PDF](https://img.shields.io/badge/Download-PDF-red?style=for-the-badge)](https://github.com/rtmalikian/screen-wellness-tether-20-20-20/raw/main/week9-screen-wellness-tether.pdf)

**[Click here to download the PDF](https://github.com/rtmalikian/screen-wellness-tether-20-20-20/raw/main/week9-screen-wellness-tether.pdf)**

One click, no sign-up, no paywall.

# Screen wellness software and the 20-20-20 evidence base: Tether, a macOS break-reminder app, and what the trials do and do not support

Raphael T. Malikian, MBBS BSc (Hons), Independent Researcher, Palmdale, California, USA. Email: rtmalikian@gmail.com. ORCID: [0009-0008-4326-4205](https://orcid.org/0009-0008-4326-4205). GitHub: github.com/rtmalikian.

Article page: https://rtmalikian.github.io/screen-wellness-tether-20-20-20/

Zenodo preprint, published 23 December 2026 (version 1). Version DOI: [10.5281/zenodo.25577619](https://doi.org/10.5281/zenodo.25577619). All-versions DOI: [10.5281/zenodo.25577618](https://doi.org/10.5281/zenodo.25577618). Record: https://zenodo.org/records/25577619. Licence: CC BY 4.0.

## Summary

Screen-break apps sell the 20-20-20 rule as settled science. This paper describes Tether, a macOS menu bar app for healthy screen breaks, and appraises the evidence for each of its features. Computer vision syndrome affects about two in three computer users: three pooled estimates are 63%, 66% and 69.0%, but the studies differ sharply. Six studies tested the rule or a reminder system; the largest had 100 participants, and in this targeted search none compared the full 20-20-20 schedule against an alternative schedule. In this targeted search, one randomised trial tested blink-reminder software (n = 46). Micro-breaks raised vigour and cut fatigue with small effects (d = 0.36 and 0.35); the performance gain was null before bias adjustment (main-analysis d = 0.16; bias-section observed d = 0.14) and significant after trim-and-fill (d = 0.22). Tether's community pulse is graded as evidence of no meaningful effect. Its other features are graded as mechanism only, mixed or weak, or unsupported. No product claim is supported until a randomised trial exists, and the paper sketches that trial: a cluster-randomised design with a symptom-score primary outcome at 12 weeks and a powered sample size of about 420 participants. This paper is a descriptive build and evidence article, not an evaluated intervention: no trial of Tether has run, and no product outcome exists for one.

## Key numbers

- Author GitHub record at extraction, 9 December 2026: 275 pull requests across 106 repositories, 95 merged, 72 closed unmerged, 108 open.
- Computer vision syndrome prevalence: 69.0% (Ccami-Bernal 2024, 103 studies, 66,577 participants), 66% (Anbesu 2023, 45 studies, 17,526 participants), 63% (Liu 2026, 11,254 people with dry eye disease).
- Six studies tested the rule or a reminder system: Johnson 2023 (n = 30), Talens-Estarelles 2023 (n = 29), Redondo 2025 (n = 24), Biswas 2026 (n = 100), Kunphol 2026 (n = 43), Ashwini 2021 (n = 46, blink reminders, not 20-20-20).
- Micro-breaks: vigour d = 0.36, fatigue d = 0.35, performance d = 0.16 (main analysis; bias-section observed d = 0.14) before bias adjustment and d = 0.22 after trim-and-fill (Albulescu 2022, 22 samples, N = 2,335).
- Social-norms messaging: d = 0.14 before bias adjustment, d = 0.01 after it (Papakonstantinou 2025, 89 RCTs, n = 85,759).
- Grading: 12 features graded by two independent graders, 7 of 12 exact agreement, the other 5 reconciled to the more conservative grade. Supported: 0. Mechanism only: 8. Evidence of no meaningful effect: 1 (community pulse). Unsupported: 3.
- Trial sketch: cluster-randomised by team, primary outcome CVS-Q symptom score change at 12 weeks, waitlist control, target about 420 participants.
- Manuscript: 31 pages, 36 references, 3 figures. Dataset version 1, SHA-256 87a857f0a3acbfe3d1641d2a33cac00fb8692b74d67edec84f0a8aeace260e94.

## Files in this repo

- week9-screen-wellness-tether.pdf: the full article (31 pages).
- week9-screen-wellness-tether.md: manuscript source.
- week9_pr_dataset.csv: the 275-item pull-request dataset, version 1.
- week9_pr_dataset_README.md: dataset codebook.
- extraction-summary.md: the extraction record.
- literature-search.md: the literature search record.
- make_figures.py: figure code.
- figures/: Figures 1-3.
- readme-correction-patch.md: prepared patch correcting three claims in the Tether README (prepared 9 December 2026, NOT applied; the manuscript discloses this).
- index.html: the journal-style article landing page (GitHub Pages).
- CITATION.cff: citation metadata with the live DOI.
- LICENSE: CC BY 4.0.

## Citation

Malikian RT. Screen wellness software and the 20-20-20 evidence base: Tether, a macOS break-reminder app, and what the trials do and do not support. 2026. Preprint. Zenodo. Version DOI: 10.5281/zenodo.25577619. All-versions DOI: 10.5281/zenodo.25577618.

## Licence

CC BY 4.0. The licence covers the author's manuscript, extraction and tabulation, not the underlying GitHub content, which remains under its own licences.

---

## Full article text

# Screen wellness software and the 20-20-20 evidence base: Tether, a macOS break-reminder app, and what the trials do and do not support

**Running head:** Tether and the 20-20-20 evidence base

**Raphael T. Malikian, MBBS BSc (Hons)**

Independent researcher, Palmdale, CA, USA

**Corresponding author:** Raphael T. Malikian, rtmalikian@gmail.com

**ORCID:** 0009-0008-4326-4205

**Article type:** Original article (descriptive build and evidence article)

**Target venue:** Applied Ergonomics (Elsevier, hybrid; subscription route)

**Keywords:** 20-20-20 rule; digital eye strain; micro-breaks

## Abstract

**Background:** Screen-break apps sell the 20-20-20 rule as settled science.

**Objectives:** To describe Tether, a break-reminder app, and appraise the evidence for each feature.

**Methods:** Targeted, single-screener search, 9 December 2026; not exhaustive. Two graders applied a pre-specified rubric.

**Results:** Computer vision syndrome affects 63%, 66% or 69.0% of users across three pooled estimates, with heterogeneity. Six studies tested the rule or a reminder system (largest n = 100). In this targeted search, none compared the full schedule with an alternative; one randomised trial tested blink-reminder software (n = 46). Micro-breaks raised vigour and cut fatigue (d = 0.36 and 0.35, small); performance was null before bias adjustment (main d = 0.16; observed d = 0.14), significant after trim-and-fill (d = 0.22). The community pulse shows no meaningful effect.

**Discussion:** Breaks ease tiredness while users keep taking them.

**Conclusions:** No product claim is supported until a randomised trial exists.

## Key Messages

- The 20-20-20 rule is association guidance with a memorable shape, not a number set a trial has tested. Four studies tested the schedule itself; the largest had 100 participants.
- Computer vision syndrome affects about two in three computer users: three pooled estimates are 63%, 66% and 69.0%, but the studies differ sharply (I² = 99.7% in the largest review; I² is the share of variation between studies, not within them).
- In this targeted search, no trial compared the full 20-20-20 schedule against an alternative schedule. The nearest reminder-software trial tested blink reminders, not 20-20-20.
- Micro-breaks raise vigour and cut fatigue with small effects. The performance gain was not significant before bias adjustment (main-analysis d = 0.16; the bias section's observed estimate was d = 0.14) and significant after trim-and-fill (d = 0.22); all three numbers belong in the record.
- Tether's community pulse is graded as evidence of no meaningful effect. Its other features are graded as mechanism only, mixed or weak, or unsupported.
- Buddy support and feedback work in other populations: step counts in adults with diabetes and exercise in older adults, not screen breaks; the buddy needs another person on the same Wi-Fi network.
- A product claim needs a product trial. Tether's trial is sketched here, with a primary outcome, a powered sample size and one stated control.

## 1. Introduction

Long hours in front of screens leave most computer users with tired, dry or sore eyes, blurred vision and headaches [1,2,6]. Three pooled estimates put computer vision syndrome, the cluster of visual symptoms after screen use, at 63% [3], 66% [4] and 69.0% [1] (precision as reported by each source). The estimates agree on scale, not size: the largest review reported I² = 99.7% [1]. A separate review of asthenopia, a broader label for tired eyes, found 51% overall and 77% among computer workers [5]. A 2026 review found people who did not follow the 20-20-20 rule were about three times as likely to report digital eye strain (odds ratio 3.04) [3]. That is a cross-sectional association, not proof the rule causes the difference.

The rule itself is simple. Every 20 minutes, look at something 20 feet away for 20 seconds [8,13]. It is widely repeated: the American Academy of Ophthalmology recommends it on its patient pages, and the American Optometric Association adds a 15-minute break every two hours [7,8]. The rule is commonly attributed to optometrist Jeffrey Anshel, who told Optometry Times he coined it around 1991 [9]; Anshel later dated it to shortly after his 1998 book on visual ergonomics [10], so the year is not settled. The numbers were chosen for memorability, not measured in a laboratory, and in this targeted search no trial had tested the full schedule (interval, duration and distance together) against an alternative schedule when this paper was written.

Tether is a macOS menu-bar app the author built to prompt healthy screen breaks [11]. This paper describes what Tether does, appraises the evidence behind each feature, grades each feature against a pre-specified rubric, and states plainly what the evidence cannot support. It is a descriptive build and evidence article, not a systematic review and not a meta-analysis.

### 1.1 Purpose of the paper

The paper asks three questions:

1. What does Tether do, and what does its public description claim?
2. What peer-reviewed evidence supports each feature, and what is missing?
3. What trial would settle whether the product works?

The answers matter beyond one app: screen-break software is a growing category whose marketing borrows the authority of trials that tested something else. The paper separates mechanism from product at each step.

## 2. Methods

### 2.1 Sources and dates

All data were collected on 9 December 2026: the GitHub record was extracted from the GitHub API with the throttled client gh-api-throttled, in three paged queries (author: rtmalikian, type: pr; 275 records), and Tether's repository was inspected the same way (README, 14 issues, 6 commits, metadata). The dataset (`week9_pr_dataset.csv`, 275 rows, SHA-256 `87a857f0a3acbfe3d1641d2a33cac00fb8692b74d67edec84f0a8aeace260e94`) and the raw API responses are deposited with the paper, so every count in §3.1 can be recomputed. The README as quoted is the version at commit `bfcb363` (7 October 2026), SHA-256 `d1bc33a10f2a4a57b69eb87447eaea38f1595733aa568943272dbef1fb44849a`.

### 2.2 Literature search

The search was targeted, not systematic: 22 topics were searched on the open web on 9 December 2026 (PubMed, publisher sites, PubMed Central), and each candidate paper was verified against its publisher or PubMed record before use; secondary explainers were used only to locate primary papers and are not cited, with one exception: a post-publication review of the Hu analysis is cited for the alternative bias-adjustment estimates that the Hu abstract does not report [36]. The README's evidence section supplied leads; every claim taken from it was re-verified independently. The search log records the 22 topics and the papers screened, but not literal query strings or per-query hit counts, which cannot be reconstructed. The reference list has 36 sources: 29 peer-reviewed journal papers, one WHO guideline, two association guidance pages, two trade-press articles, the product repository and one post-publication review. Excluded: blog and vendor explainers, industry surveys without peer review, and papers outside screen breaks. No systematic-review checklist applies to a targeted search, but it is reported in the spirit of PRISMA: sources, dates, screening and exclusions are stated.

### 2.3 Grading scheme

Each feature was graded against a pre-specified rubric, published with this paper as `grading-rubric.md`. The grades are:

- **Supported:** at least one controlled trial or meta-analysis tested the feature as built, or a near-identical intervention, in a comparable population, with a positive result on a claimed outcome.
- **Mechanism only:** the mechanism has controlled evidence, but the feature as built has not been tested. Sub-grades: **weak** (mechanism evidence only from populations or settings far from macOS office workers, or from at most two small studies, or the feature only refines timing or personalisation of an already-supported delivery) and **mixed** (two or more controlled studies report results in opposite directions).
- **Evidence of no meaningful effect:** a meta-analysis, or two or more controlled trials, shows the mechanism's effect is null or negligible once publication bias is accounted for.
- **Unsupported:** no controlled evidence exists for the mechanism or for the feature.
- **Out of scope for a health grade:** the feature makes no health claim.

A trial counts as controlled only with a control or comparison group; uncontrolled before-after studies do not raise a grade above "mechanism only". Every feature, including the ergonomics tab and the roadmap items, is graded inside this one scheme, with a decision trail for each grade in Table 5 and Table A1. Two graders applied the rubric separately (the author, and a second grader given the rubric, the README and the evidence sections; the second grader accidentally saw the draft grades for seven features, so grading was not fully blinded, see the peer-review record); agreement is reported in §3.7.

"Dose-response" here means comparing the full 20-20-20 schedule (interval, duration and distance together) against an alternative schedule; a study that varied one dimension only, such as the interval, is not a dose-response trial of the rule.

### 2.4 Scope and position of the author

This paper describes a piece of software and appraises the evidence behind its features; it does not report an evaluated intervention. No trial has tested Tether, and no user outcome, usage figure or user quote for Tether appears here. Nothing here is a clinical recommendation or advice about any reader's health, eyes, medication or care. Tether is a wellness tool, not a medical device.

The author built Tether and is its only developer: a healthcare founder and operator who bootstrapped and ran a direct primary care clinic as chief executive officer and now builds clinical artificial intelligence. He is not currently licensed or practising, and this paper makes no claim to clinical authority. The author has no industry affiliations and no commercial interest in Tether beyond authorship; the app is free and open source under the MIT licence. The author's position is a limitation, stated here rather than hidden.

## 3. Results

### 3.1 The author's GitHub record

The author's verified GitHub record on 9 December 2026 stood at 275 pull requests across 106 repositories: 95 merged (34.5% of all; 56.9% of the 167 closed), 72 closed unmerged, and 108 open (Table 1, Figure 1). Ten are new since the previous paper (created 3–9 December 2026): four merged, five open and one closed unmerged on 9 December 2026 (Table 2). Four older pull requests changed status (three from open to merged, one from open to closed), reconciling exactly with the change in the totals (Figure 2). The record is series furniture: pull-request counts show building activity, not product quality.

**Table 1. The author's GitHub pull-request record, Week 8 vs Week 9**

| | Week 8 (2 Dec 2026) | Week 9 (9 Dec 2026) | Change |
|---|---:|---:|---:|
| Total pull requests | 265 | 275 | +10 |
| Merged | 88 | 95 | +7 |
| Closed unmerged | 70 | 72 | +2 |
| Open | 107 | 108 | +1 |
| Distinct repositories | 105 | 106 | +1 |
| Merged share of all | 33.2% | 34.5% | +1.3 pp |
| Merged share of closed | 55.7% | 56.9% | +1.2 pp |

pp = percentage points. Merged share of closed uses 88/158 (Week 8) and 95/167 (Week 9). Week 8 figures are taken from the deposited Week 8 dataset (`week8_pr_dataset.csv`), not from the Week 8 manuscript.

**Table 2. Ten pull requests new since Week 8**

| Pull request | Created (UTC) | Status on 9 Dec 2026 |
|---|---|---|
| PyHealth #1808 | 4 Dec 2026 | Merged |
| PyHealth #1819 | 6 Dec 2026 | Merged |
| claude-mem #6883 | 7 Dec 2026 | Merged |
| LEANN #541 | 9 Dec 2026 | Merged |
| sentence-transformers #4510 | 3 Dec 2026 | Open |
| lumose #1076 | 3 Dec 2026 | Open |
| cocoindex #2887 | 3 Dec 2026 | Open |
| livekit #5319 | 5 Dec 2026 | Open |
| cognee #7057 | 7 Dec 2026 | Open |
| anything-llm #7496 | 8 Dec 2026 | Closed unmerged |

![Figure 1. The author's GitHub pull-request record, Week 8 vs Week 9. Counts from the deposited datasets.](figures/figure1-pr-outcomes-week8-week9.png)

![Figure 2. Ten pull requests new since Week 8, by status on 9 December 2026.](figures/figure2-week9-movement.png)

### 3.2 What Tether does

Tether is a macOS menu-bar app, built in Swift and SwiftUI, first committed on 7 October 2026 and last pushed on 28 October 2026. It has 0 stars, 0 subscribers (watchers) and 0 forks, and the repository has no pull requests at all (repo-level search, total_count 0). Its Features section lists eight items:

1. **20-20-20 eye-break overlay** every 20 minutes, with a 20-second countdown.
2. **Movement breaks** every 30 minutes.
3. **Pomodoro timer**, 25 minutes of work and 5 of rest, with a long break every fourth sprint; all timings adjustable.
4. **Buddy system** over local Wi-Fi, with no accounts or servers.
5. **Community pulse**, showing how many of your buddies are on a break right now (a worldwide aggregate is a version-2 plan, not shipped).
6. **Blink-rate eye tracking** by webcam, described as 100% on-device.
7. **Feedback loops**: a two-tap daily check-in and seven-day trends.
8. **Optional AI and coding-tool usage awareness**: the frontmost app name only, never message contents or keystrokes, off by default, plus a nudge when typing or clicking does not stop.

The ergonomics tab appears only in the FAQ: it covers screen distance and height, chair and posture, keyboard and wrist position, lighting, and break cadence. The README's privacy section states break history, feedback and buddy names are stored as encrypted JSON on the device, nothing is uploaded, and "the app makes zero network calls in v1 (buddy discovery uses your local network only)". The two halves contradict each other: local Wi-Fi buddy discovery is network activity, and the planned Sparkle auto-updates (issue #8) would add update checks. The accurate statement is that the app makes no remote-server calls in version 1 but uses the local network; these claims are reported, not verified. The repository description promises the app will "reduce eye strain, sedentary fatigue and burnout with science-backed break reminders", with "hourly movement breaks", while the README says every 30 minutes. The corrected wording is prepared as a patch with this paper and awaits the author's application before submission (see §4).

The roadmap lists a version 1.1 (HealthKit sleep correlation, weekly reflection card, commitment mode, streak-free design review) and a version 2 (global mesh, opt-in cloud pulse), noting the mesh "needs a backend host decision and privacy review". A worldwide mesh cannot run under the version-1 guarantees as written. Fourteen open issues, all enhancement, all opened 7 October 2026, cover adaptive break cadence (#1), calendar-aware breaks (#2), Focus mode during pomodoro (#3), rotating break activities (#4), snooze with reason (#5), a weekly report (#6), a desktop widget and Apple Shortcuts (#7), Sparkle auto-updates (#8), an accessibility pass (#9), localisation (#10), buddy challenges (#11), nudge consent and quiet hours (#12), international crisis resources (#13), and unit tests for the engines (#14). For grading: issue #1 proposes suggestions only, settings never changing without explicit user approval; issue #5 caps snooze at two per break; issue #12 sets quiet hours at 10 pm to 8 am by default.

### 3.3 The 20-20-20 rule: what the trials say

Digital eye strain is recurrent ocular symptoms and signs related specifically to screen viewing, and the TFOS Lifestyle report concludes interventions for it are not well established [12]. Six studies tested the rule or a reminder system directly (Table 4): four tested the schedule itself, two evaluated a reminder programme. In this targeted search, no trial compared the full 20-20-20 schedule against an alternative schedule.

**Table 4. Direct tests of the 20-20-20 rule or a reminder system**

| Study | Design | n | What was tested | Outcome | Result |
|---|---|---:|---|---|---|
| Johnson and Rosenfield 2023 [13] | Crossover, 4 occasions, 40-min tablet reading | 30 | 20-sec breaks every 5, 10 or 20 min, or no break | Symptoms, reading speed, accuracy | Symptoms rose every session (p < 0.001); break schedule had no significant effect on symptoms (p = 0.70), speed (p = 0.93) or accuracy (p = 0.55) |
| Talens-Estarelles 2023 [14] | Uncontrolled, webcam-verified reminders, 2 weeks | 29 | Personalised 20-20-20 reminders | CVS-Q (Computer Vision Syndrome Questionnaire), OSDI (Ocular Surface Disease Index), SANDE (Symptom Assessment in Dry Eye); tear-film and binocular signs | Symptoms fell (p ≤ 0.045); break behaviour changed (p ≤ 0.015); at 1 week after stopping, symptom scores were not significantly different from pre-management values and not significantly greater than at end of treatment (p > 0.05); no change in tear-film or ocular-surface signs (p ≥ 0.089); accommodative facility improved (p = 0.010) |
| Redondo 2025 [15] | Crossover, 40-min reading, 4 conditions | 24 | No break; one break at 20 min; break every 10 min; self-paced | Eye irritation and strain; near-induced transient myopia | Irritation and strain higher with no break than every 10 min (p < 0.001 / p = 0.04) or self-paced (p = 0.008 / p = 0.04); no significant difference was reported for the single break at 20 min; near-induced transient myopia higher with no break |
| Biswas 2026 [16] | Controlled lab experiment, 40-min laptop gaming | 100 | 20-20-20 adherence vs non-adherence | Near point of accommodation and convergence, vergence facility | Less deterioration in all three binocular measures (p < 0.05) |
| Kunphol and Tultrairatana 2026 [17] | Quasi-experimental, EyeLeo reminders every 20 min, 3 weeks | 43 | 20-20-20 reminder programme | CVS severity and prevalence | Severity fell (p < 0.001); prevalence 100% at baseline to 41.9% at week 3 (18 of 43 still symptomatic); uninterpretable without a control group, no effect estimate reported |
| Ashwini 2021 [18] | Single-blinded RCT, 15 days use + 15 days without | 46 | Blink-reminder software, 8 reminders/min vs low-dose control 1/min | OSDI, blink rate | 46 analysed (23 per arm) after 4 early dropouts were excluded; within the intervention arm, OSDI improved from baseline to the final follow-up (p = 0.021); between arms at the final visit, OSDI (p = 0.014) and observed blink rate (p = 0.049) differed; gains carried over after cessation |

Johnson and Rosenfield ran the cleanest test of the interval (Table 4) [13]: symptoms rose every session (p < 0.001), and the break schedule made no significant difference to symptoms, reading speed or accuracy. The authors conclude (paraphrased) these results do not support 20-second scheduled breaks as a treatment for digital eye strain. In Redondo's trial (Table 4) [15], eye irritation and strain were higher with no break than with a break every 10 minutes or with self-paced breaks, as was near-induced transient myopia (a temporary short-sighted shift after near work). The single break at 20 minutes, closest to the rule, has no significant difference reported in the published abstract. Biswas is the largest direct test (Table 4) [16]: those who followed the rule showed less deterioration in near point of accommodation, near point of convergence and vergence facility (p < 0.05). The endpoints are binocular-vision signs, not symptoms, the session was a single 40 minutes, and the comparison was adherence against non-adherence rather than one schedule against another, so it does not settle the dose-response question.

Talens-Estarelles is the only direct test that verified compliance by webcam and measured tear-film and binocular signs objectively (Table 4) [14]. Symptoms on the CVS-Q, OSDI and SANDE scales fell (p ≤ 0.045) and break behaviour changed (p ≤ 0.015), but one week after the reminders stopped, symptom scores were no longer significantly different from pre-management values, yet were also not significantly greater than at end of treatment (p > 0.05), and no tear-film or ocular-surface sign changed (p ≥ 0.089). One binocular measure improved: accommodative facility, the speed of shifting focus between near and far (p = 0.010). With no control group the symptom fall cannot be separated from expectation.

Kunphol and Tultrairatana evaluated the EyeLeo reminder programme (Table 4) [17]: mean symptom severity fell (p < 0.001) and prevalence fell from 100% at baseline to 41.9% at week 3, and a baseline prevalence of 100% means the sample was symptomatic by construction. Without a control group the numbers are uninterpretable as an effect estimate and are not carried into the abstract or key messages.

Ashwini is the nearest trial of reminder software as a product, and it tested blink reminders, not the 20-20-20 rule (Table 4) [18]. Forty-six participants were analysed (23 per arm) after four early dropouts were excluded. Within the intervention arm, symptom scores improved from baseline to the final follow-up (p = 0.021); at the final visit, symptom scores and observed blink rate differed between arms (p = 0.014 and p = 0.049). The gains carried over after the software was stopped. The trial is small and in dry-eye users, but it is this review's only randomised reminder-app trial, and it already implements two features a Tether trial needs: an active low-dose control and post-withdrawal follow-up.

Two reviews put the direct tests in context. Singh and colleagues pooled 45 randomised trials (4,497 participants) and found no high-certainty evidence for any intervention for computer vision syndrome [19]: blue-light blocking spectacles did not reduce visual fatigue (3 trials, low certainty); omega-3 improved dry-eye symptoms only (2 trials, low certainty); break-based interventions were too few to pool. A Cochrane review of blue-light filtering lenses alone (17 trials) found they may not attenuate eye-strain symptoms (low certainty) and probably have little or no effect on visual acuity (moderate certainty) [20]. The two reviews cover different interventions and must not be lumped together.

### 3.4 Micro-breaks, movement and sedentary time

A meta-analysis of micro-breaks, breaks of ten minutes or less, across 22 samples and 2,335 participants is the best evidence for short breaks [21]. Micro-breaks raised vigour (d = 0.36, 95% CI 0.16–0.55; 9 samples, n = 913; I² = 41.2%) and reduced fatigue (d = 0.35, 95% CI 0.19–0.50; 9 samples, n = 803; I² = 0.0%). The prediction interval was [−0.15, 0.86] for vigour, [0.16, 0.53] for fatigue, and [−0.53, 0.86] for performance: the vigour and performance gains may not appear in a new study. The overall performance effect was d = 0.16 (95% CI −0.04 to 0.37; 15 samples, n = 1,132; I² = 59.5%), not significant before adjustment; the Egger test for missing small studies was significant (intercept −2.63, p = 0.048), and the trim-and-fill estimate, which imputes the missing studies, was d = 0.22 (95% CI 0.02–0.43), statistically significant. The trim-and-fill estimate is paired in the source with the bias section's observed d = 0.14 (95% CI −0.07 to 0.36), not with the main-analysis d = 0.16, which is the abstract's estimate. The authors call the effects "statistically significant but small": d ≈ 0.35 is small. One defensible analytic choice, adjusting for publication bias, flips the performance claim, so both numbers are reported.

The World Health Organization recommends adults limit sedentary time [22], but that guidance concerns total sedentary time, not 30-minute reminder breaks; six controlled trials (N = 232) found two to three minutes of light exercise every 30 minutes reduced musculoskeletal discomfort and fatigue with no productivity loss [23]. Duran and colleagues ran a randomised crossover in 11 people across five eight-hour conditions [24]: only five-minute walks every 30 minutes attenuated the glucose response (iAUC, a summary of the blood-sugar rise after a meal; p = 0.017). All break doses lowered systolic blood pressure versus uninterrupted sitting, with the largest falls for five-minute walks every 30 minutes (−4.3 mmHg) and one-minute walks every hour (−5.2 mmHg), a non-monotonic pattern. The physiology is acute: responses at the point of use, in a laboratory.

A 2026 meta-analysis pooled 39 of 53 eligible studies of activity breaks [25]. Breaks under ten minutes lowered the glucose response (standardised mean difference −0.30; full-text 95% CI −0.43 to −0.16) and the insulin response (SMD −0.30, 95% CI −0.46 to −0.14); the abstract gives the glucose interval as −0.43 to −0.13, and the full-text value is used here. Walking breaks and breaks every 15–20 minutes were largest (glucose SMD −0.51, a subgroup result). Heterogeneity was high (glucose I² = 80.1%, insulin I² = 87.2%), all trials were acute and laboratory-based, and the median trial had 14 participants. Table 6 summarises the movement-break evidence. Kowalsky and colleagues ran a randomised crossover in 14 people across two four-hour conditions [26]. Overall outcomes did not differ significantly (p > 0.05). A post-hoc analysis of single time points found a mental-fatigue difference at hour 4 (−0.48 on a log scale, Bonferroni-adjusted p = 0.005, d = 0.37). A post-hoc time-point result in a 14-person crossover is hypothesis-generating, not confirmatory.

**Table 6. Movement-break evidence summary**

| Study | Design | n | Intervention | Outcome | Result |
|---|---|---:|---|---|---|
| Radwan 2022 [23] | Systematic review, 6 controlled trials | 232 | 2–3 min light exercise every 30 min | Musculoskeletal discomfort, fatigue, productivity | Discomfort and fatigue reduced; no productivity loss |
| Duran 2023 [24] | Randomised crossover, five 8-hour conditions | 11 | Walks of 1 or 5 min every 30 or 60 min | Glucose iAUC, systolic BP | Only 5-min walks every 30 min attenuated glucose (p = 0.017); all doses lowered BP versus uninterrupted sitting |
| Gale 2026 [25] | Meta-analysis, 39 pooled of 53 eligible | 58 arms in 38 trials (glucose), 42 arms in 29 trials (insulin) | Activity breaks under 10 min | Glucose and insulin iAUC | Glucose SMD −0.30 (95% CI −0.43 to −0.16); insulin SMD −0.30 (95% CI −0.46 to −0.14); walking and 15–20-min breaks largest |
| Kowalsky 2021 [26] | Randomised crossover, two 4-hour conditions | 14 | Hourly resistance-exercise breaks | Mental fatigue, acceptability | Overall outcomes not different (p > 0.05); post-hoc mental fatigue hour 4 (Bonferroni-adjusted p = 0.005, d = 0.37) |

### 3.5 Pomodoro timing

Three small student trials sharing authors from the same Maastricht group tested fixed break schedules in single sessions; none tested 25/5 in office knowledge work over weeks. Biwer and colleagues randomised 110 students to one day of self-study with fixed schedules (24/6 or 12/3) or self-chosen breaks [27]; 87 were analysed. Fixed schedules brought less fatigue and distraction and more concentration and motivation; task completion and mental effort did not differ. Smits and colleagues randomised 111 students to a two-hour session with Pomodoro breaks, Flowtime breaks or self-regulated breaks; 17 were removed before analysis, leaving 94 analysed [28]. Pomodoro breaks led to a faster increase in fatigue, and Pomodoro and Flowtime breaks to a faster decrease in motivation, than self-regulated breaks; but there were no overall differences in fatigue, motivation, productivity, task completion or flow between conditions. Göksu and colleagues randomised 176 students to a 60-minute reading task with Pomodoro or self-regulated breaks [29]: comprehension did not differ significantly (12.93 vs 12.23 of 20; one-sided p = 0.056, two-sided ≈ 0.11; d = 0.24), and self-regulated breaks brought better mood.

A scoping review of 32 studies with 5,270 participants reported "three RCTs (n = 87)" with intervals of 24/6 and 12/3 [30]. That is Biwer's three arms counted as three trials: Biwer alone randomised 110 participants, of whom 87 were analysed. The review adds no independent randomised evidence, and its figure of about 20% less fatigue is Biwer restated. The full text rates study quality "moderate to high" and overall certainty "moderate to low"; publication bias was suggested, not formally assessed. Eighty-eight per cent of included studies reported positive outcomes; the search ran to May 2023, before Smits and Göksu.

### 3.6 Buddy, feedback and social norms

Two randomised trials support buddy features in other populations. Patel and colleagues randomised 361 people for one year to support from a chosen family member or friend, competition with strangers, collaboration with strangers, or a control [31]. Chosen-partner support added 503 steps a day against the control (95% CI 103–903; p = 0.01); competition added 606 (95% CI 201–1011; p = 0.003); collaboration with strangers added 280, not significant (p = 0.16). Competition's point estimate was larger, but with no head-to-head test reported and overlapping intervals, superiority is not established; Tether has no competition feature in any case. There were no differences in weight or HbA1c (blood sugar). Takeda and Takatori randomised 65 older adults (47 analysed at 24 weeks: 24 intervention, 23 control) to 12 weeks of home exercise with weekly five-to-ten-minute buddy check-ins or a control [32]. Outdoor walking at the 24-week follow-up was 73.5 minutes a day against 42.7 (p = 0.030, f = 0.38); muscle-strength exercise time did not differ.

Feedback on behaviour has a small pooled effect: Krukowski and colleagues reviewed 19 studies with 3,261 participants, and the feedback-against-no-feedback estimate (corrected d = 0.29, 95% CI 0.16–0.43) rests on 9 comparisons in 6 studies (I² = 9.1%) [33]. The original article reported d = 0.73 (95% CI 0.09–1.37), a superseded value: a February 2024 correction fixed two standard errors treated as standard deviations. The README already cites the corrected 0.29, and the earlier draft of this paper wrongly claimed it cited the superseded 0.73. That error is corrected here.

The community pulse rests on social-norms messaging, whose evidence is small and method-dependent under bias adjustment. Papakonstantinou and colleagues pre-registered a meta-analysis of 89 randomised trials (n = 85,759) [34]. The frequentist (conventional) estimate was d = 0.14 (the abstract's d = 0.10 does not match the full text); the Bayesian model-averaged estimate was also d = 0.14 (95% credible interval 0.09–0.19, the Bayesian range of plausible values); a strongly-informative-prior sensitivity gave d = 0.16 (95% CrI 0.11–0.21). After publication-bias adjustment the estimate was d = 0.01 (95% CrI 0.00–0.09; the authors describe the Bayes factor, BF01 = 0.11, as strong evidence for no effect). Heterogeneity (τ, the between-study standard deviation) was 0.18 in the frequentist model; only 10 of 89 studies elicited participants' perceived norms pre-intervention, so whether messaging changed norm perceptions remains unclear. A second-order meta-analysis of 14 meta-analyses (1,638 primary studies, about 30 million participants) found an unadjusted nudge effect of d = 0.27, falling to d = 0.004 after adjusting for publication bias (abstract-reported; the abstract does not name the adjustment method) [35]. That near-zero value is method-dependent: a post-publication review of the same analysis reports that the PET-PEESE adjustment produces the near-zero estimate (d = 0.003–0.004), while robust Bayesian model averaging gives d = 0.29 (95% CI 0.15–0.43) and trim-and-fill gives d = 0.27 [36]. The adjusted estimate is therefore essentially zero under one adjustment, not under all of them; most source reviews were rated low or critically low in quality.

Two limits qualify the buddy feature: it needs another person on the same Wi-Fi network running Tether on a Mac, so solo or remote workers have no buddy; and the evidence comes from step-count and exercise trials in other populations, not screen breaks, so the Patel benefit applies only to users with a buddy.

### 3.7 Grades in summary

Table 5 summarises the grades. No feature is graded supported: nothing was tested as built. The second grader agreed with 7 of the 12 version-2 grades; the other 5 were reconciled conservatively. Figure 3 plots the pooled effects.

**Table 5. Grades for every Tether feature**

| Feature | Grade | Population and setting | One-line reason |
|---|---|---|---|
| 20-20-20 eye-break overlay | Mechanism only, mixed | Young adults and students; 40-minute lab sessions and 2–3-week reminders | Controlled tests of the schedule point in different directions; the exact triplet was never compared against an alternative. |
| Movement breaks every 30 min | Mechanism only | Office workers and laboratory volunteers; acute trials, median 14 per trial | Consistent controlled evidence for movement, but no trial tested a reminder that prompts it. |
| Pomodoro 25/5 | Mechanism only, mixed | Students in single sessions; one Maastricht group | One student trial favours fixed schedules (Biwer); two favour self-regulation or find no difference (Smits; Göksu). |
| Buddy system over local Wi-Fi | Mechanism only, weak | Adults with diabetes in a 1-year steps trial; older adults exercising at home | Two trials in other populations support buddy accountability; none tested a software buddy for screen breaks. |
| Community pulse | Evidence of no meaningful effect | 89 RCTs across domains; generic social-norms messaging | After bias adjustment, one synthesis gives d = 0.01 and another gives near zero under PET-PEESE only (d = 0.27 to 0.29 under other adjustments). |
| Blink-rate eye tracking | Mechanism only, weak | Computer users with dry eye; one small trial, 15 days | One small trial of blink reminders, not of webcam-triggered nudging; the rest is correlational. |
| Feedback loops (daily check-in and trends) | Mechanism only | General adults in physical-activity self-monitoring trials | Feedback beats no feedback at d = 0.29 (9 comparisons in 6 studies; I² = 9.1%), but no trial tested a check-in and trends display in a break app. |
| AI and coding-tool usage awareness | Unsupported | No trial population; the mechanism is untested | No trial tested awareness of AI-tool time against any health outcome. |
| Ergonomics tab | Unsupported | No trial population; guidance-grade advice only | The FAQ claims the tab helps with desk ergonomics; no trial tested ergonomic advice delivered as an app tab. |
| Adaptive break cadence (issue #1) | Mechanism only, mixed | Students in single sessions; young adults in laboratory reading | Schedule evidence conflicts directly; feedback-driven adaptation itself has no trial. |
| Snooze with reason (issue #5) | Unsupported | No trial population; the mechanism is untested | No trial tested snoozing a break reminder or recording a reason for it. |
| Calendar-aware breaks (issue #2) | Mechanism only, weak | Office workers for the break mechanism; students and laboratory reading for timing | The break mechanism is evidenced; calendar timing itself has no trial and the timing evidence is from students and laboratory reading. |

![Pooled effects from the published syntheses behind the grades, in three panels by outcome](figures/figure3-published-pooled-effects.png)

Figure 3. Pooled effects behind the grades, by outcome. Points are pooled standardised mean differences with 95% intervals (feedback: 9 comparisons in 6 studies). Panels are not comparable. * Gale values are iAUC reductions, sign-flipped (un-flipped SMD −0.30). Plain reading: breaks ease tiredness a little; movement helps blood sugar briefly; social-norms messages do not change behaviour.

## 4. Discussion

The evidence for screen breaks is real, borrowed and thin, in that order. Short breaks ease tiredness and fatigue in the short term, and movement breaks improve blood-sugar and blood-pressure responses acutely. None of that was tested in the product. The strongest statement about Tether is that its mechanisms are plausible. The weakest is the one its repository description makes: that the app reduces eye strain. That claim is not supported. The honest replacement is: Tether reminds you to take breaks. Short breaks can make your eyes feel less tired while you keep taking them. Whether Tether itself helps has not been tested.

The community pulse is the clearest case of a feature the evidence does not support. Two independent syntheses of social-norms messaging find an effect that is small before bias adjustment and essentially zero after the adjustment each applied, though other adjustments of one synthesis give d = 0.27 to 0.29. The pulse may motivate some users, but it is graded as evidence of no meaningful effect because its health claim (seeing buddies on a break changes behaviour) has no support. The 20-20-20 overlay sits in a different position: four studies tested the schedule itself with results pointing in different directions, and the rubric grades it as mechanism only, mixed. In this targeted search, the exact numbers were never compared against an alternative schedule, and no trial tested the full triplet.

The paper's own correction narrative needed correcting. The earlier draft claimed the README cited the superseded uncorrected Krukowski effect (d = 0.73); it does not: the README already cites the corrected 0.29. The Kowalsky half stands: the README reports only the post-hoc hour-4 fatigue result, not the overall null. The corrected README text, dated 9 December 2026, is prepared as a patch with this paper and awaits the author's application before submission. If it is never applied, those claims stay wrong. The patch also corrects the repository description and the privacy sentence, which should say the app makes no calls to a remote server in version 1 but does use the local network.

Every limitation in this review points in a known direction. Uncontrolled studies overstate effects, because expectation and the passage of time are counted as treatment. Publication bias overstates effects, because negative studies go unpublished, as the performance and social-norms results both show. Small samples make estimates imprecise; single sessions say nothing about weeks of use. Populations far from office workers limit how far a result travels (healthy gamers, students, older adults exercising at home). The direction is the same in each case: the published record is more favourable to break interventions than the true effect. In the micro-break results, the performance headline reverses under bias adjustment: the gain is significant after trim-and-fill adjustment (from the bias section's observed d = 0.14) [21]; the merged-share improvement in Table 1 is 1.2 percentage points.

Tether prompts a 20-second overlay every 20 minutes, a movement break every 30 minutes, a Pomodoro cycle every 25 minutes, and a nudge when typing does not stop. The trials say nothing about reminder fatigue, because they tested one prompt at a time for minutes or days. The app's design acknowledges the risk (snooze with reason, at most twice per break; quiet hours from 10 pm to 8 am), but acknowledgement is not evidence, and no adherence data exist for Tether at all. Any product claim must be read with that in mind: breaks help users feel less tired while they keep taking them, and the evidence says nothing about how long they do.

The author's position is the paper's main bias: he built the product. The grading rubric and the second grader are controls on that bias, not a cure. The GitHub record in §3.1 carries no evidential weight in the grading; the trial sketch in §5.1 is a sketch, not a protocol.

What the evidence supports is narrower than the marketing: some breaks, on some schedules, ease symptoms short-term; moving during the day helps blood-sugar and blood-pressure responses acutely; feedback helps a little. None of these findings is specific to the 20-20-20 numbers, and none is a property of an app. A user who looks away often, walks briefly and often, and tracks their own behaviour will get most of what the evidence offers, with or without software. The software's job is to make that behaviour easier to sustain, and whether it does that is an empirical question no one has yet asked.

## 5. Conclusions

Computer vision syndrome affects about two in three computer users (three pooled estimates: 63%, 66% and 69.0%), and the 20-20-20 rule is the most widely repeated advice. The rule's numbers were chosen for memorability, not measured in a trial. Four studies tested the schedule itself and two more evaluated reminder programmes; the largest had 100 participants, the longest programme was three weeks, and in this targeted search no trial compared the full schedule against an alternative. Micro-breaks raise vigour and cut fatigue with small effects; the performance gain depends on bias adjustment. Movement breaks improve acute metabolic responses. Pomodoro timing rests on three small student trials sharing authors from the same Maastricht group, all single sessions. Buddy support and feedback work in other populations and behaviours, with small effects. The community pulse shows no meaningful effect. Tether's features are graded as mechanism only, mixed or weak, or unsupported, except the pulse, graded as evidence of no meaningful effect. No claim for the product is supported until a randomised trial exists, sketched below.

### 5.1 Future work

The trial Tether needs is a cluster-randomised trial in office workers, with teams as the randomisation unit so buddy features do not contaminate the control arm. The primary outcome is change in CVS-Q symptom score at 12 weeks; the control is a waitlist (the app after 12 weeks). The trial is open-label (participants cannot be blinded) with blinded outcome assessment; secondary outcomes are objective (blink rate by webcam; break-taking from logs). Adherence is defined twice and both definitions reported: log-based exposure (the proportion of prompted breaks delivered) and verified break-taking (the proportion of prompts followed by a webcam-confirmed 20-second gaze away). A powered sample size starts from the fatigue effect of d = 0.35 at two-sided alpha = 0.05 and power = 0.80. For two equal arms, the normal-approximation size per arm is 2 × (1.959964 + 0.841621)² / 0.35² = 128.14, so 129 participants per arm if randomised individually. Cluster-randomising by team, with an intraclass correlation (similarity within a team) of 0.05 and a mean cluster size of 10, gives a design effect of 1 + (10 − 1) × 0.05 = 1.45; 129 × 1.45 = 187.05, so 188 per arm and 376 in total. Allowing for 10% attrition (10% of recruits lost), 376 divided by 0.90 = 417.8, so at least 418 participants; the recruitment target is 420 (210 per arm, 21 teams of 10 per arm). The trial must be registered and ethics-reviewed; this sketch is not a protocol.

An uncontrolled workplace deployment would be a feasibility study only: whether people keep the app running and tolerate the reminders, not whether it works. It must be reported as hypothesis-generating, with no effect estimate drawn from it.

## Declarations

**Funding:** None.

**Conflicts of interest:** None. The author built Tether and is its only developer. He has no industry affiliations and no commercial interest in the app beyond authorship. Tether is free and open source under the MIT licence.

**Data availability:** The GitHub datasets and raw API responses for this paper (`week9_pr_dataset.csv`, `week9_pr_dataset_README.md`, `week8_pr_dataset.csv`, `search_all_count.json`, `search_all_p1.json`, `search_all_p2.json`, `search_all_p3.json`, `repo_tether.json`, `readme_tether.json`, `issues_tether.json`, `prs_tether.json`, `commits_tether.json`) are submitted as supplementary files with the paper. The literature search log (`literature-search.md`), the grading rubric (`peer-review/grading-rubric.md`), the second grading (`peer-review/second-grading.md`) and the peer-review record (`peer-review/`) are deposited alongside.

**AI assistance:** During the preparation of this work the author used Muse, an AI assistant, for literature searching, drafting support and editing. The author reviewed the full text and takes full responsibility for its content.

**CRediT author statement:** Raphael T. Malikian: Conceptualization, Methodology, Software, Investigation, Writing – original draft, Writing – review and editing. Sole author.

**Pre-submission peer review:** The draft received structured multi-agent pre-submission peer review under the author's published protocol. The human author reviewed every comment and is accountable for the final text.

**Licence:** CC BY 4.0.

## Declaration of generative AI and AI-assisted technologies in the writing process

During the preparation of this work the author used Muse in order to search the literature, support drafting and edit the text. After using this tool, the author reviewed and edited the content as needed and takes full responsibility for the content of the published article.

## References

1. Ccami-Bernal F, et al. Prevalence of computer vision syndrome: a systematic review and meta-analysis. J Optom. 2024;17(1):100482. doi:10.1016/j.optom.2023.100482. PMID: 37866176.
2. Sheppard AL, Wolffsohn JS. Digital eye strain: prevalence, measurement and amelioration. BMJ Open Ophthalmol. 2018;3:e000146. doi:10.1136/bmjophth-2018-000146.
3. Liu Z, He Q, Liu Y, Wei R, Yang H. Global prevalence and risk factors of digital eye strain: a systematic review and meta-analysis. Ophthalmic Physiol Opt. 2026. doi:10.1007/s44402-026-00219-9. PMID: 43024191.
4. Anbesu EW, Lema AK. Prevalence of computer vision syndrome: a systematic review and meta-analysis. Sci Rep. 2023;13:1801. doi:10.1038/s41598-023-28750-6. PMID: 36720986.
5. Song F, Liu Y, Zhao Z, Shang X, Wang Y, Lai M, He M, Chen Y. Clinical manifestations, prevalence, and risk factors of asthenopia: a systematic review and meta-analysis. J Glob Health. 2026;16:04053. doi:10.7189/jogh.16.04053. PMID: 41648943.
6. Rosenfield M. Computer vision syndrome: a review of ocular causes and potential treatments. Ophthalmic Physiol Opt. 2011;31(5):502-515. doi:10.1111/j.1475-1313.2011.00834.x.
7. American Academy of Ophthalmology. Computers, digital devices, and eye strain. Accessed 9 December 2026. https://www.aao.org/eye-health/tips-prevention/computer-eye-strain
8. American Optometric Association. Computer vision syndrome. Accessed 9 December 2026. https://www.aoa.org/healthy-eyes/eye-and-vision-conditions/computer-vision-syndrome
9. Chou B. Deconstructing the 20-20-20 rule for digital eye strain. Optometry Times. 22 February 2018. https://www.optometrytimes.com/view/deconstructing-20-20-20-rule-digital-eye-strain
10. Anshel JR. Behind the creation of the 20-20-20 rule for digital eye strain. Optometry Times. 25 April 2023. https://www.optometrytimes.com/view/behind-the-creation-of-the-20-20-20-rule-for-digital-eye-strain
11. Tether. GitHub repository. https://github.com/rtmalikian/tether. Accessed 9 December 2026. README, issues and commits as at 9 December 2026; README SHA-256 d1bc33a10f2a4a57b69eb87447eaea38f1595733aa568943272dbef1fb44849a.
12. Wolffsohn JS, et al. TFOS Lifestyle: Impact of the digital environment on the ocular surface. Ocul Surf. 2023;28:213-252. doi:10.1016/j.jtos.2023.04.004. PMID: 37062428.
13. Johnson S, Rosenfield M. 20-20-20 Rule: Are These Numbers Justified? Optom Vis Sci. 2023;100(1):52-56. doi:10.1097/OPX.0000000000001971.
14. Talens-Estarelles C, et al. The effects of breaks on digital eye strain, dry eye and binocular vision: Testing the 20-20-20 rule. Cont Lens Anterior Eye. 2023;46(2):101744. doi:10.1016/j.clae.2022.101744. PMID: 35963776.
15. Redondo B, et al. The impact of break schedules on digital eye strain symptoms and ocular accommodation during prolonged near work. Exp Eye Res. 2025;258:110463. doi:10.1016/j.exer.2025.110463. PMID: 40466853.
16. Biswas V, Majumder R, Kumar R, Awasthi S, Singh R. Effect of the 20-20-20 rule during laptop gaming on binocular vision and dry eye parameters in healthy adults. Strabismus. 2026:1-8. doi:10.1080/09273972.2026.2748362. PMID: 42929271.
17. Kunphol E, Tultrairatana S. The effectiveness of a digital break reminder based on the 20-20-20 rule on computer vision syndrome among hospital support staff. J Prev Med Assoc Thai. 2026;16(1):18-31.
18. Ashwini DL, Ve RS, Nosch D, Wilmot N. Efficacy of blink software in improving the blink rate and dry eye symptoms in visual display terminal users: a single-blinded randomized control trial. Indian J Ophthalmol. 2021;69(10):2643-2648. doi:10.4103/ijo.IJO_3405_20. PMID: 34571605. PMCID: PMC8597488.
19. Singh S, et al. Interventions for the management of computer vision syndrome: a systematic review and meta-analysis. Ophthalmology. 2022;129(10):1192-1215. doi:10.1016/j.ophtha.2022.05.009.
20. Singh S, et al. Blue-light filtering spectacle lenses for visual performance, sleep, and macular health in adults. Cochrane Database Syst Rev. 2023;(8):CD013244. doi:10.1002/14651858.CD013244.pub2.
21. Albulescu P, et al. "Give me a break!" A systematic review and meta-analysis on the efficacy of micro-breaks for increasing well-being and performance. PLoS One. 2022;17(8):e0272460.
22. World Health Organization. WHO guidelines on physical activity and sedentary behaviour. Geneva: WHO; 2020. https://www.who.int/publications/i/item/9789240015128
23. Radwan A, et al. Effects of active microbreaks on the physical and mental well-being of office workers: a systematic review. Cogent Eng. 2022;9:2026206. doi:10.1080/23311916.2022.2026206.
24. Duran AT, et al. Breaking up prolonged sitting to improve cardiometabolic risk: dose-response analysis of a randomized crossover trial. Med Sci Sports Exerc. 2023;55(5):847-855. doi:10.1249/MSS.0000000000003109.
25. Gale JT, et al. The acute effects of interrupting prolonged sitting with regular activity breaks on postprandial glucose and insulin in adults: a systematic review and meta-analysis. Obes Rev. 2026;27(11):e70152. doi:10.1111/obr.70152. PMID: 42070794.
26. Kowalsky RJ, et al. Acceptability and impact of office-based resistance exercise breaks. Workplace Health Saf. 2021;69(8):359-365. doi:10.1177/2165079920983820.
27. Biwer F, et al. Understanding effort regulation: comparing 'Pomodoro' breaks and self-regulated breaks. Br J Educ Psychol. 2023;93(Suppl 2):353-367. doi:10.1111/bjep.12593.
28. Smits EJC, Wenzel N, de Bruin A. Investigating the effectiveness of self-regulated, Pomodoro, and Flowtime break-taking techniques among students. Behav Sci. 2025;15(7):861. doi:10.3390/bs15070861.
29. Göksu A, Wiradhany W, de Bruin ABH. When to take a break: comparing effects of systematic short (Pomodoro) and self-regulated breaks on subjective experience and actual learning. Behav Sci. 2026;16(7):1158. doi:10.3390/bs16071158.
30. Ogut E. Assessing the efficacy of the Pomodoro technique in enhancing anatomy lesson retention during study sessions: a scoping review. BMC Med Educ. 2025;25:1440. doi:10.1186/s12909-025-08001-0.
31. Patel MS, et al. Effect of behaviorally designed gamification with social incentives on lifestyle modification among adults with uncontrolled diabetes: a randomized clinical trial. JAMA Netw Open. 2021;4(5):e2110255. doi:10.1001/jamanetworkopen.2021.10255.
32. Takeda H, Takatori K. The effect of a buddy-style intervention on physical activity in community-dwelling older adults with disabilities: a 24-week follow-up of a randomized controlled trial. Clin Rehabil. 2022;36(12):1590-1600. doi:10.1177/02692155221111924.
33. Krukowski RA, Denton AH, König LM. Impact of feedback generation and presentation on self-monitoring behaviors, dietary intake, physical activity, and weight: a systematic review and meta-analysis. Int J Behav Nutr Phys Act. 2024;21:3. doi:10.1186/s12966-023-01555-6.
34. Papakonstantinou T, et al. A systematic review and meta-analysis of the effectiveness of social norms messaging approaches for improving health behaviours in developed countries. Nat Hum Behav. 2025;9(12):2632-2650. doi:10.1038/s41562-025-02275-6.
35. Hu B, Xia Z, Guo Q, Lu C, Constantino SM, Ju X. Assessing nudge impact: a comprehensive second-order meta-analysis. J Behav Decis Mak. 2025;38(5):e70053. doi:10.1002/bdm.70053.
36. Schimmack U. Assessing Nudge Impact: A Comprehensive Second-Order Monster-Analysis. Replicability-Index. 9 September 2026. [replicationindex.com](https://replicationindex.com/2026/09/09/assessing-nudge-impact-a-comprehensive-second-order-monster-analysis/)

## Appendix A. Tether feature-to-evidence mapping, in full

**Table A1. Decision trail for every Tether feature, graded against the rubric in §2.3**

| Feature | Grade | Population and setting | Decision trail |
|---|---|---|---|
| 20-20-20 eye-break overlay | Mechanism only, mixed | Young adults (Johnson, Redondo), healthy gamers (Biswas), symptomatic users (Talens-Estarelles), hospital staff (Kunphol); none are office workers over weeks | Direct tests exist but point in different directions: Johnson and Rosenfield [13] found no schedule effect on symptoms; Biswas [16] found less deterioration in binocular signs; Redondo [15] found frequent and self-paced breaks better than none but no reported difference for a single break at 20 minutes; Talens-Estarelles [14] and Kunphol and Tultrairatana [17] are uncontrolled. The exact triplet was never compared against an alternative schedule, so "supported" is not available; the controlled evidence is mixed, not absent, so "unsupported" is not available either. Population: young adults, students, healthy gamers, symptomatic users, close to screen workers but not office workers over weeks. |
| Movement breaks every 30 min | Mechanism only | Office workers in short trials (Radwan); laboratory volunteers in acute crossovers (Duran, Gale) | Consistent controlled evidence for the mechanism: Radwan [23], Duran [24] and Gale [25] all find movement breaks help, but every study is acute and laboratory-based, and none tested a reminder app. The feature as built is untested, so "supported" is not available. Population: laboratory volunteers, office workers in short trials: the closest mechanism evidence in the paper. |
| Pomodoro 25/5 | Mechanism only, mixed | Students in single sessions, one Maastricht group | Biwer [27] favours fixed schedules; Smits [28] and Göksu [29] favour self-regulation or find no difference. Three small student trials sharing authors from the same Maastricht group, all single sessions, none in office knowledge work. The controlled evidence conflicts, so the sub-grade is mixed. |
| Buddy system over local Wi-Fi | Mechanism only, weak | Adults with uncontrolled diabetes (Patel); community-dwelling older adults with disabilities (Takeda) | Patel [31] and Takeda and Takatori [32] both find buddy support helps, but both are in other populations (adults with uncontrolled diabetes in a steps trial; older adults exercising at home) and neither involved screen breaks or a software buddy. Two small-to-moderate trials, both far from the target population, so the sub-grade is weak. The feature also needs another person on the same Wi-Fi network, which limits who can use it. |
| Community pulse | Evidence of no meaningful effect | 89 RCTs across many domains and populations; generic messaging, not break apps | The direct social-norms synthesis finds no meaningful effect after bias adjustment: Papakonstantinou [34] d = 0.01 after adjustment. The broader second-order nudge synthesis is small before adjustment and method-dependent after it: Hu [35] d = 0.004 under the abstract's headline adjustment (abstract-reported), while other adjustments leave about 0.27–0.29 [36]. The pulse rests on the direct social-norms result; the broader average does not rescue it. |
| Blink-rate eye tracking | Mechanism only, weak | Computer users with dry eye (Ashwini); single small trial | One small randomised trial of blink-reminder software (Ashwini [18], n = 46 computer users with dry eye) found symptom and blink-rate improvement, but it tested fixed-frequency reminders, not webcam measurement that triggers a reminder when the rate stays low. The rest of the mechanism evidence is correlational: blink rate collapses during screen use and lower rates track symptom scores. One small trial of a near-but-different intervention, so the sub-grade is weak. |
| Feedback loops (daily check-in and trends) | Mechanism only | General adult populations in physical-activity self-monitoring trials | Krukowski [33] pools feedback against no feedback at d = 0.29 on 9 comparisons in 6 studies (I² = 9.1%). The feedback mechanism has controlled evidence, but no trial tested a daily check-in and trend display inside a break app. |
| AI and coding-tool usage awareness | Unsupported | No trial population; no controlled evidence exists | No trial tested awareness of time spent in AI assistants or coding tools against any health outcome. The non-stop typing and clicking nudge is a break prompt with mechanism evidence [21,23], but it is a subsidiary element; the feature as built and as named is usage awareness, and that operative mechanism is untested. Absence of evidence, not evidence of absence. |
| Ergonomics tab | Unsupported | No trial population; advice checked against association guidance only | The tab advises on screen distance and height, chair and posture, keyboard and wrist position, lighting, and break cadence, and the FAQ answers "Does Tether help with desk ergonomics?" with "Yes", so the feature carries a health claim. The advice is standard and guidance-grade [8], but no trial tested ergonomic advice delivered as an app tab against any outcome. Absence of evidence for a claimed effect. |
| Adaptive break cadence (issue #1) | Mechanism only, mixed | Students in single sessions (Biwer, Smits, Göksu); young adults in laboratory reading (Redondo) | The schedule evidence conflicts directly: Biwer [27] favours fixed schedules, Smits [28] finds no overall difference with fatigue rising faster under Pomodoro, Göksu [29] and Redondo [15] favour self-paced or self-regulated breaks. Feedback scores as a driver of cadence adaptation have no trial at all. The conflict is the defining feature, so the sub-grade is mixed. |
| Snooze with reason (issue #5) | Unsupported | No trial population; no controlled evidence exists | No controlled evidence exists for snoozing a break reminder or for recording a reason. The feature may help adherence, but no trial has tested that. |
| Calendar-aware breaks (issue #2) | Mechanism only, weak | Office workers for the break mechanism (Radwan); students and laboratory readers for timing | No trial tested timing breaks around calendar events. The operative mechanism is still break prompting, which has controlled microbreak evidence [21,23], so the feature is graded on that mechanism rather than as unsupported; the calendar is a delivery refinement, like Pomodoro timing. The timing-specific evidence comes only from students in single sessions and young adults in laboratory reading, so the sub-grade is weak. |

Sources: as cited in the table.




