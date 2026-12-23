# Extraction summary: Week 9, Screen wellness software and the 20-20-20 evidence base (Tether)

Extraction date: 9 December 2026. Source: GitHub REST API through
`~/workspace/bin/gh-api-throttled`, calls run one at a time with the
wrapper's built-in delay. This extraction is COMPLETE: 275 of 275 pull
requests fetched across three pages. Every number in the manuscript must
trace to the files listed here.

## Author record

Query `author:rtmalikian type:pr`. The count check (`search_all_count.json`)
returned a total count of 275 pull requests. Page 1 fetched cleanly
(`search_all_p1.json`, 100 items). Page 2 fetched cleanly
(`search_all_p2.json`, 100 items). Page 3 fetched cleanly
(`search_all_p3.json`, 75 items). All three pages agree on
`total_count` 275, and the combined 275 items carry 275 unique ids.
No rate-limit error occurred at any point in this run.

Verified Week 9 figures:

- Total pull requests: 275 (up from 265 on 2 December 2026, Week 8)
- Merged: 95 (up from 88)
- Closed unmerged: 72 (up from 70)
- Open: 108 (up from 107)
- Distinct repositories: 106 (up from 105)
- Merged share of all requests: 34.5% (95 of 275). Merged among closed requests: 56.9% (95 of 167).
- New pull requests since the Week 8 extraction (rows present in this
  dataset but absent from `week8_pr_dataset.csv`): 10, created 3 to 9
  December 2026, of which 4 merged (PyHealth #1808, PyHealth #1819,
  claude-mem #6883, LEANN #541), 5 open (sentence-transformers #4510,
  lumose #1076, cocoindex #2887, livekit #5319, cognee #7057) and 1 closed
  unmerged (anything-llm #7496). A further 4 requests changed status
  since Week 8: cognee #5341, LEANN #497 and claude-mem #6717 moved
  from open to merged, and anything-llm #7376 moved from open to closed
  unmerged. The three movements reconcile exactly: merged 88 to 95
  (4 new + 3 status changes), closed unmerged 70 to 72 (1 new + 1 status
  change), open 107 to 108 (5 new - 4 status changes), total 265 to 275.
  Note: claude-mem #6717 was created on 2 December 2026 and already
  stood in the Week 8 dataset as open; it is a status change, not a new
  row. LEANN #541 was created and merged on 9 December 2026, the day of
  this extraction.

The file `week9_pr_dataset.csv` holds all 275 rows (SHA-256
87a857f0a3acbfe3d1641d2a33cac00fb8692b74d67edec84f0a8aeace260e94).

## Tether repository (rtmalikian/tether)

Fetched the same day through the same throttled wrapper:

- Created 7 October 2026; last push 28 October 2026; language Swift; size 93 KB;
  MIT licence; default branch main; 0 stars, 0 watchers, 0 forks.
- Description: macOS menu bar app for healthy screen breaks: 20-20-20 eye
  strain relief reminders, Pomodoro focus timer, hourly movement breaks and
  buddy accountability.
- Pull requests in the author record naming Tether: 0. Tether was built
  directly in its own repository, not through pull requests.
- Commits (`commits_tether.json`): 6 in total, 5 on 7 October 2026 and 1 on
  28 October 2026 (live GitHub Pages preview plus README demo link).
- Issues (`issues_tether.json`): 14 open, all labelled enhancement, all opened
  7 October 2026: adaptive break cadence from feedback scores; calendar-aware
  breaks; Focus-mode integration; rotating break activity suggestions;
  snooze with reason; weekly report; desktop widget and Apple Shortcuts;
  Sparkle auto-updates and notarised release automation; accessibility pass;
  localisation via String Catalogs; buddy challenges; nudge consent and quiet
  hours; international crisis resources; unit tests for the engines.
- README (`readme_tether.md`, 15,545 characters, SHA-256
  d1bc33a10f2a4a57b69eb87447eaea38f1595733aa568943272dbef1fb44849a; GitHub blob SHA 8a35075e70d60b93dfc655ea2f7316c10f1a0670): six features (20-20-20 eye-break
  overlay, 30-minute movement breaks, Pomodoro timer, buddy system over local
  Wi-Fi, community pulse, ergonomics tab), an evidence section citing 18
  sources, privacy guarantees (100% on-device, no accounts, no analytics),
  and a roadmap (v1.1, v2 global mesh, later iOS companion).
- Topics: 20-20-20-rule, accountability-buddy, break-reminder,
  digital-wellbeing, eye-strain-relief, focus-timer, health-app, macos,
  macos-app, menu-bar-app, pomodoro-timer, productivity-app,
  screen-break-reminder, sedentary-lifestyle, swiftui.

## What this means for the paper

The paper is a descriptive build and evidence article, not a contribution
count paper. Its GitHub numbers are the author's overall verified record
(275 pull requests, 95 merged, 106 repositories) for context, and Tether's
own repository record (6 commits, 14 open issues, 0 pull requests, 0 stars)
for the build itself. No Tether pull request exists to count, and the paper
says so plainly: the absence of external pull requests is a finding about a
young solo-built product, not a gap to fill with other numbers.
